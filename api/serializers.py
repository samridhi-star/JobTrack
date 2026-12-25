from rest_framework import serializers
from accounts.models import Application,Resume
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from accounts.models import ApplicationStatusHistory

class ApplicationSerializer(serializers.ModelSerializer):

    class Meta:
        model = Application
        fields = ['id', 'company', 'role', 'status', 'applied_date']

    def validate_company(self, value):
        if len(value.strip()) < 3:
            raise serializers.ValidationError(
            "Company name must have at least 3 characters."
        )

        return value

    def validate(self, data):
        company = data.get('company', self.instance.company if self.instance else None)
        role = data.get('role', self.instance.role if self.instance else None)

        user = self.context['request'].user

        applications = Application.objects.filter(
        user=user,
        company__iexact=company,
        role__iexact=role
    )

        if self.instance:
            applications = applications.exclude(pk=self.instance.pk)

        if applications.exists():
            raise serializers.ValidationError(
            "This application already exists."
        )

        return data


class UserProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']

class ChangePasswordSerializer(serializers.Serializer):

    old_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True)
    confirm_password = serializers.CharField(required=True)

    def validate(self, data):

        if data['new_password'] != data['confirm_password']:
            raise serializers.ValidationError(
            "New passwords do not match."
        )

        try:
            validate_password(
                data['new_password'],
                user=self.context.get('user')
)

        except DjangoValidationError as e:
            raise serializers.ValidationError({
            "new_password": e.messages
        })

        return data


class ResumeSerializer(serializers.ModelSerializer):

    class Meta:
        model = Resume
        fields = ['id', 'resume', 'uploaded_at']
        read_only_fields = ['id', 'uploaded_at']

    def validate_resume(self, value):
        if not value.name.lower().endswith('.pdf'):
            raise serializers.ValidationError(
                "Only PDF files are allowed."
            )

        if value.size > 5 * 1024 * 1024:
            raise serializers.ValidationError(
                "File size must be less than 5 MB."
            )

        return value

class ApplicationStatusHistorySerializer(serializers.ModelSerializer):

    class Meta:
        model = ApplicationStatusHistory
        fields = ['id', 'old_status', 'new_status', 'changed_at']