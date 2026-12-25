
from django.db import transaction
from django.db.models import Count, Q
from django.contrib.auth.hashers import check_password
from django.shortcuts import get_object_or_404

from rest_framework import status, serializers
from rest_framework.decorators import api_view, permission_classes
from rest_framework.pagination import PageNumberPagination
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.authtoken.models import Token

from drf_spectacular.utils import extend_schema, inline_serializer

from accounts.models import (
    Application,
    Resume,
    ApplicationStatusHistory,
)

from .serializers import (
    ApplicationSerializer,
    UserProfileSerializer,
    ChangePasswordSerializer,
    ResumeSerializer,
    ApplicationStatusHistorySerializer,
)


# PAGINATION

class MyPagination(PageNumberPagination):
    page_size = 2


# APPLICATION LIST AND CREATE

@extend_schema(
    methods=['GET'],
    operation_id='application_list',
    responses=inline_serializer(
        name='ApplicationListResponse',
        fields={
            'count': serializers.IntegerField(),
            'next': serializers.URLField(allow_null=True),
            'previous': serializers.URLField(allow_null=True),
            'results': ApplicationSerializer(many=True),
        }
    )
)
@extend_schema(
    methods=['POST'],
    operation_id='application_create',
    request=ApplicationSerializer,
    responses={201: ApplicationSerializer}
)
@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def application_list_api(request):

    if request.method == 'GET':

        applications = Application.objects.filter(
            user=request.user
        ).order_by('-applied_date', '-id')

        search = request.GET.get('search')

        if search:
            applications = applications.filter(
                Q(company__icontains=search) |
                Q(role__icontains=search)
            )

        status_filter = request.GET.get('status')

        if status_filter:
            applications = applications.filter(
                status=status_filter
            )

        paginator = MyPagination()

        page = paginator.paginate_queryset(
            applications,
            request
        )

        serializer = ApplicationSerializer(
            page,
            many=True
        )

        return paginator.get_paginated_response(
            serializer.data
        )

    elif request.method == 'POST':

        serializer = ApplicationSerializer(
            data=request.data,
            context={'request': request}
        )

        if serializer.is_valid():

            with transaction.atomic():

                application = serializer.save(
                    user=request.user
                )

                ApplicationStatusHistory.objects.create(
                    application=application,
                    old_status='',
                    new_status=application.status
                )

            return Response(
                serializer.data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# APPLICATION DETAIL, UPDATE AND DELETE

@extend_schema(
    methods=['GET'],
    operation_id='application_detail',
    responses=ApplicationSerializer
)
@extend_schema(
    methods=['PATCH'],
    operation_id='application_partial_update',
    request=ApplicationSerializer,
    responses=ApplicationSerializer
)
@extend_schema(
    methods=['PUT'],
    operation_id='application_update',
    request=ApplicationSerializer,
    responses=ApplicationSerializer
)
@extend_schema(
    methods=['DELETE'],
    operation_id='application_delete',
    responses={204: None}
)
@api_view(['GET', 'PATCH', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def application_detail_api(request, pk):

    application = get_object_or_404(
        Application,
        id=pk,
        user=request.user
    )

    if request.method == 'GET':

        serializer = ApplicationSerializer(application)

        return Response(serializer.data)

    elif request.method == 'PATCH':

        old_status = application.status

        serializer = ApplicationSerializer(
            application,
            data=request.data,
            context={'request': request},
            partial=True
        )

        if serializer.is_valid():

            serializer.save()

            new_status = application.status

            if old_status != new_status:

                ApplicationStatusHistory.objects.create(
                    application=application,
                    old_status=old_status,
                    new_status=new_status
                )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    elif request.method == 'PUT':

        old_status = application.status

        serializer = ApplicationSerializer(
            application,
            data=request.data,
            context={'request': request}
        )

        if serializer.is_valid():

            serializer.save()

            new_status = application.status

            if old_status != new_status:

                ApplicationStatusHistory.objects.create(
                    application=application,
                    old_status=old_status,
                    new_status=new_status
                )

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    elif request.method == 'DELETE':

        application.delete()

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )


# USER PROFILE

@extend_schema(
    methods=['GET'],
    operation_id='user_profile',
    responses=UserProfileSerializer
)
@extend_schema(
    methods=['PATCH'],
    operation_id='user_profile_update',
    request=UserProfileSerializer,
    responses=UserProfileSerializer
)
@api_view(['GET', 'PATCH'])
@permission_classes([IsAuthenticated])
def user_profile_api(request):

    if request.method == 'GET':

        serializer = UserProfileSerializer(
            request.user
        )

        return Response(serializer.data)

    elif request.method == 'PATCH':

        serializer = UserProfileSerializer(
            request.user,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():

            serializer.save()

            return Response(serializer.data)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


# CHANGE PASSWORD

@extend_schema(
    operation_id='change_password',
    request=ChangePasswordSerializer,
    responses={
        200: inline_serializer(
            name='ChangePasswordResponse',
            fields={
                'message': serializers.CharField()
            }
        )
    }
)
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def change_password_api(request):

    serializer = ChangePasswordSerializer(
        data=request.data,
        context={'user': request.user}
    )

    if serializer.is_valid():

        user = request.user

        if not check_password(
            serializer.validated_data['old_password'],
            user.password
        ):

            return Response(
                {
                    "error": "Old password is incorrect."
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        user.set_password(
            serializer.validated_data['new_password']
        )

        user.save()

        Token.objects.filter(user=user).delete()

        return Response({
            "message": (
                "Password changed successfully. "
                "Please login again."
            )
        })

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# RESUME UPLOAD, RETRIEVE AND DELETE

@extend_schema(
    methods=['GET'],
    operation_id='resume_retrieve',
    responses=ResumeSerializer
)
@extend_schema(
    methods=['POST'],
    operation_id='resume_upload',
    request=ResumeSerializer,
    responses={201: ResumeSerializer}
)
@extend_schema(
    methods=['DELETE'],
    operation_id='resume_delete',
    responses={
        200: inline_serializer(
            name='ResumeDeleteResponse',
            fields={
                'message': serializers.CharField()
            }
        )
    }
)
@api_view(['GET', 'POST', 'DELETE'])
@permission_classes([IsAuthenticated])
def resume_api(request):

    if request.method == 'GET':

        try:

            resume = Resume.objects.get(
                user=request.user
            )

            serializer = ResumeSerializer(
                resume,
                context={'request': request}
            )

            return Response(serializer.data)

        except Resume.DoesNotExist:

            return Response(
                {
                    "error": "Resume not uploaded yet."
                },
                status=status.HTTP_404_NOT_FOUND
            )

    elif request.method == 'POST':

        serializer = ResumeSerializer(
            data=request.data
        )

        if serializer.is_valid():

            new_file = serializer.validated_data['resume']

            try:

                resume = Resume.objects.get(
                    user=request.user
                )

                old_file = resume.resume

                resume.resume = new_file
                resume.save()

                if old_file:
                    old_file.delete(save=False)

            except Resume.DoesNotExist:

                resume = Resume.objects.create(
                    user=request.user,
                    resume=new_file
                )

            return Response(
                ResumeSerializer(
                    resume,
                    context={'request': request}
                ).data,
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    elif request.method == 'DELETE':

        try:

            resume = Resume.objects.get(
                user=request.user
            )

            resume.resume.delete(save=False)
            resume.delete()

            return Response(
                {
                    "message": "Resume deleted successfully."
                },
                status=status.HTTP_200_OK
            )

        except Resume.DoesNotExist:

            return Response(
                {
                    "error": "Resume not found."
                },
                status=status.HTTP_404_NOT_FOUND
            )


# APPLICATION STATUS HISTORY

@extend_schema(
    operation_id='application_status_history',
    responses=ApplicationStatusHistorySerializer(many=True)
)
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def application_status_history_api(request, pk):

    application = get_object_or_404(
        Application,
        id=pk,
        user=request.user
    )

    history = ApplicationStatusHistory.objects.filter(
        application=application
    ).order_by('-changed_at')

    serializer = ApplicationStatusHistorySerializer(
        history,
        many=True
    )

    return Response(serializer.data)


# APPLICATION ANALYTICS

@extend_schema(
    operation_id='application_analytics',
    responses=inline_serializer(
        name='ApplicationAnalyticsResponse',
        fields={
            'total_applications': serializers.IntegerField(),
            'applied': serializers.IntegerField(),
            'interview': serializers.IntegerField(),
            'selected': serializers.IntegerField(),
            'rejected': serializers.IntegerField(),
        }
    )
)
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def analytics_api(request):

    applications = Application.objects.filter(
        user=request.user
    )

    data = applications.aggregate(
        total_applications=Count('id'),
        applied=Count(
            'id',
            filter=Q(status='APPLIED')
        ),
        interview=Count(
            'id',
            filter=Q(status='INTERVIEW')
        ),
        selected=Count(
            'id',
            filter=Q(status='SELECTED')
        ),
        rejected=Count(
            'id',
            filter=Q(status='REJECTED')
        )
    )

    return Response(data)
