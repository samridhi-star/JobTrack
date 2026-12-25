from django.test import TestCase
from rest_framework.test import APITestCase
from django.urls import reverse
from accounts.models import Application, ApplicationStatusHistory
from django.contrib.auth.models import User
from unittest.mock import patch
from accounts.models import Application, ApplicationStatusHistory
from django.contrib.auth.models import User

class ApplicationAPITest(APITestCase):

    def test_unauthorized_user_cannot_access_applications(self):
        response = self.client.get('/api/')

        self.assertEqual(response.status_code, 401)

    def test_authenticated_user_can_access_applications(self):
        from django.contrib.auth.models import User

        user = User.objects.create_user(
            username='testuser',
            password='testpass123'
    )

        self.client.force_authenticate(user=user)

        response = self.client.get('/api/')

        self.assertEqual(response.status_code, 200)

    def test_user_cannot_access_other_users_application(self):
        from django.contrib.auth.models import User
        from accounts.models import Application

        user1 = User.objects.create_user(username='user1', password='test123')
        user2 = User.objects.create_user(username='user2', password='test123')

        application = Application.objects.create(
        user=user2,
        company='Google',
        role='Developer',
        status='APPLIED'
    )

        self.client.force_authenticate(user=user1)

        response = self.client.get(f'/api/{application.id}/')

        self.assertEqual(response.status_code, 404)

    def test_authenticated_user_can_create_application(self):
        from django.contrib.auth.models import User

        user = User.objects.create_user(
        username='creator',
        password='test123'
    )

        self.client.force_authenticate(user=user)

        data = {
        'company': 'Microsoft',
        'role': 'Backend Developer',
        'status': 'APPLIED'
    }

        response = self.client.post('/api/', data)

        self.assertEqual(response.status_code, 201)
    
    def test_invalid_application_data_is_rejected(self):
        from django.contrib.auth.models import User

        user = User.objects.create_user(
        username='invaliduser',
        password='test123'
    )

        self.client.force_authenticate(user=user)

        data = {
        'company': 'Google',
        'role': 'Developer',
        'status': 'INVALID'
    }

        response = self.client.post('/api/', data)

        self.assertEqual(response.status_code, 400)
    
    def test_user_can_update_own_application(self):
        from django.contrib.auth.models import User
        from accounts.models import Application

        user = User.objects.create_user(
        username='updateuser',
        password='test123'
    )

        application = Application.objects.create(
        user=user,
        company='Google',
        role='Developer',
        status='APPLIED'
    )

        self.client.force_authenticate(user=user)

        response = self.client.patch(
        f'/api/{application.id}/',
        {'status': 'INTERVIEW'}
    )

        self.assertEqual(response.status_code, 200)

        application.refresh_from_db()
        self.assertEqual(application.status, 'INTERVIEW')

    def test_user_can_delete_own_application(self):
        from django.contrib.auth.models import User
        from accounts.models import Application

        user = User.objects.create_user(
        username='deleteuser',
        password='test123'
    )

        application = Application.objects.create(
        user=user,
        company='Amazon',
        role='Python Developer',
        status='APPLIED'
    )

        self.client.force_authenticate(user=user)

        response = self.client.delete(
        f'/api/{application.id}/'
    )

        self.assertEqual(response.status_code, 204)

        self.assertFalse(
        Application.objects.filter(id=application.id).exists()
    )

    def test_user_cannot_delete_other_users_application(self):
        from django.contrib.auth.models import User
        from accounts.models import Application

        user1 = User.objects.create_user(username='userA', password='test123')
        user2 = User.objects.create_user(username='userB', password='test123')

        application = Application.objects.create(
        user=user2,
        company='Amazon',
        role='Developer',
        status='APPLIED'
    )

        self.client.force_authenticate(user=user1)

        response = self.client.delete(f'/api/{application.id}/')

        self.assertEqual(response.status_code, 404)

        self.assertTrue(
        Application.objects.filter(id=application.id).exists()
    )

    def test_user_can_view_own_profile(self):
        from django.contrib.auth.models import User

        user = User.objects.create_user(
        username='profileuser',
        password='test123',
        email='test@gmail.com'
    )

        self.client.force_authenticate(user=user)

        response = self.client.get('/api/profile/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['username'], 'profileuser')
        self.assertEqual(response.data['email'], 'test@gmail.com')

    def test_user_can_update_own_profile(self):
        from django.contrib.auth.models import User

        user = User.objects.create_user(
        username='patchuser',
        password='test123',
        email='old@gmail.com'
    )

        self.client.force_authenticate(user=user)

        response = self.client.patch(
        '/api/profile/',
        {'email': 'new@gmail.com'}
    )

        self.assertEqual(response.status_code, 200)

        user.refresh_from_db()
        self.assertEqual(user.email, 'new@gmail.com')

    def test_user_can_change_password(self):
        from django.contrib.auth.models import User

        user = User.objects.create_user(
        username='passworduser',
        password='OldPass@123'
    )

        self.client.force_authenticate(user=user)

        data = {
        'old_password': 'OldPass@123',
        'new_password': 'NewPass@456',
        'confirm_password': 'NewPass@456'
    }

        response = self.client.post('/api/change-password/', data)

        self.assertEqual(response.status_code, 200)

        user.refresh_from_db()
        self.assertTrue(user.check_password('NewPass@456'))

    def test_password_change_fails_with_wrong_old_password(self):
        from django.contrib.auth.models import User

        user = User.objects.create_user(
        username='wrongpassuser',
        password='OldPass@123'
    )

        self.client.force_authenticate(user=user)

        data = {
        'old_password': 'WrongPass@123',
        'new_password': 'NewPass@456',
        'confirm_password': 'NewPass@456'
    }

        response = self.client.post('/api/change-password/', data)

        self.assertEqual(response.status_code, 400)

        user.refresh_from_db()
        self.assertTrue(user.check_password('OldPass@123'))

    def test_password_change_fails_when_passwords_do_not_match(self):
        from django.contrib.auth.models import User

        user = User.objects.create_user(
        username='mismatchuser',
        password='OldPass@123'
    )

        self.client.force_authenticate(user=user)

        data = {
        'old_password': 'OldPass@123',
        'new_password': 'NewPass@456',
        'confirm_password': 'DifferentPass@789'
    }

        response = self.client.post('/api/change-password/', data)

        self.assertEqual(response.status_code, 400)

        user.refresh_from_db()
        self.assertTrue(user.check_password('OldPass@123'))

    def test_unauthenticated_user_cannot_update_application(self):
        from django.contrib.auth.models import User
        from accounts.models import Application

        user = User.objects.create_user(
        username='owner',
        password='test123'
    )

        application = Application.objects.create(
        user=user,
        company='Google',
        role='Developer',
        status='APPLIED'
    )

        response = self.client.patch(
        f'/api/{application.id}/',
        {'status': 'INTERVIEW'}
    )

        self.assertEqual(response.status_code, 401)

        application.refresh_from_db()
        self.assertEqual(application.status, 'APPLIED')

    def test_unauthenticated_user_cannot_delete_application(self):
        from django.contrib.auth.models import User
        from accounts.models import Application

        user = User.objects.create_user(
        username='deleteowner',
        password='test123'
    )

        application = Application.objects.create(
        user=user,
        company='Amazon',
        role='Developer',
        status='APPLIED'
    )

        response = self.client.delete(
        f'/api/{application.id}/'
    )

        self.assertEqual(response.status_code, 401)

        self.assertTrue(
        Application.objects.filter(id=application.id).exists()
    )


    def test_unauthenticated_user_cannot_view_profile(self):
        response = self.client.get('/api/profile/')

        self.assertEqual(response.status_code, 401)


    def test_unauthenticated_user_cannot_change_password(self):
        response = self.client.post('/api/change-password/', {
            'old_password': 'test123',
            'new_password': 'new123',
            'confirm_password': 'new123'
        })

        self.assertEqual(response.status_code, 401)


    def test_duplicate_application_is_rejected(self):
        from django.contrib.auth.models import User
        from accounts.models import Application

        user = User.objects.create_user(
            username='duplicateuser',
            password='test123'
        )

        Application.objects.create(
            user=user,
            company='Google',
            role='Developer',
            status='APPLIED'
        )

        self.client.force_authenticate(user=user)

        response = self.client.post('/api/', {
            'company': 'Google',
            'role': 'Developer',
            'status': 'APPLIED'
        })

        self.assertEqual(response.status_code, 400)


    def test_application_search_and_status_filter(self):
        from django.contrib.auth.models import User
        from accounts.models import Application

        user = User.objects.create_user(
            username='filteruser',
            password='test123'
        )

        Application.objects.create(
            user=user,
            company='Microsoft',
            role='Developer',
            status='APPLIED'
        )

        Application.objects.create(
            user=user,
            company='Google',
            role='Tester',
            status='INTERVIEW'
        )

        self.client.force_authenticate(user=user)

        search_response = self.client.get('/api/?search=Microsoft')
        self.assertEqual(search_response.status_code, 200)
        self.assertEqual(search_response.data['count'], 1)

        status_response = self.client.get('/api/?status=INTERVIEW')
        self.assertEqual(status_response.status_code, 200)
        self.assertEqual(status_response.data['count'], 1)


    def test_application_pagination(self):
        from django.contrib.auth.models import User
        from accounts.models import Application

        user = User.objects.create_user(
            username='pageuser',
            password='test123'
        )

        for i in range(3):
            Application.objects.create(
                user=user,
                company=f'Company{i}',
                role='Developer',
                status='APPLIED'
            )

        self.client.force_authenticate(user=user)

        response = self.client.get('/api/?page=1')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data['results']), 2)


    def test_user_can_view_own_application_status_history(self):
        user = User.objects.create_user(
            username='historyuser',
            password='test123'
        )

        application = Application.objects.create(
            user=user,
            company='Google',
            role='Developer',
            status='APPLIED'
        )

        ApplicationStatusHistory.objects.create(
            application=application,
            old_status='APPLIED',
            new_status='INTERVIEW'
        )

        self.client.force_authenticate(user=user)

        response = self.client.get(
            f'/api/{application.id}/history/'
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['old_status'], 'APPLIED')
        self.assertEqual(response.data[0]['new_status'], 'INTERVIEW')


    def test_user_cannot_view_other_users_application_history(self):
        user1 = User.objects.create_user(
            username='historyuser1',
            password='test123'
        )

        user2 = User.objects.create_user(
            username='historyuser2',
            password='test123'
        )

        application = Application.objects.create(
            user=user2,
            company='Amazon',
            role='Developer',
            status='APPLIED'
        )

        self.client.force_authenticate(user=user1)

        response = self.client.get(
            f'/api/{application.id}/history/'
        )

        self.assertEqual(response.status_code, 404)


    def test_history_created_only_when_status_changes(self):
        user = User.objects.create_user(
            username='historychangeuser',
            password='test123'
        )

        application = Application.objects.create(
            user=user,
            company='Microsoft',
            role='Developer',
            status='APPLIED'
        )

        self.client.force_authenticate(user=user)

        # Same status: no history should be created
        self.client.patch(
            f'/api/{application.id}/',
            {'status': 'APPLIED'}
        )

        self.assertEqual(
            ApplicationStatusHistory.objects.filter(
                application=application
            ).count(),
            0
        )

        # Changed status: history should be created
        self.client.patch(
            f'/api/{application.id}/',
            {'status': 'INTERVIEW'}
        )

        self.assertEqual(
            ApplicationStatusHistory.objects.filter(
                application=application
            ).count(),
            1
        )

    def test_analytics_returns_correct_counts(self):
        user = User.objects.create_user(
            username='analyticsuser',
            password='test123'
        )

        Application.objects.create(
            user=user, company='Google',
            role='Developer', status='APPLIED'
        )
        Application.objects.create(
            user=user, company='Amazon',
            role='Developer', status='INTERVIEW'
        )
        Application.objects.create(
            user=user, company='Microsoft',
            role='Developer', status='INTERVIEW'
        )

        self.client.force_authenticate(user=user)
        response = self.client.get('/api/analytics/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['total_applications'], 3)
        self.assertEqual(response.data['applied'], 1)
        self.assertEqual(response.data['interview'], 2)
        self.assertEqual(response.data['selected'], 0)
        self.assertEqual(response.data['rejected'], 0)

    def test_analytics_only_shows_own_applications(self):
        user1 = User.objects.create_user(
            username='analyticsuser1',
            password='test123'
        )
        user2 = User.objects.create_user(
            username='analyticsuser2',
            password='test123'
        )

        Application.objects.create(
            user=user1, company='Google',
            role='Developer', status='APPLIED'
        )
        Application.objects.create(
            user=user2, company='Amazon',
            role='Developer', status='SELECTED'
        )

        self.client.force_authenticate(user=user1)
        response = self.client.get('/api/analytics/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['total_applications'], 1)
        self.assertEqual(response.data['applied'], 1)
        self.assertEqual(response.data['selected'], 0)

    def test_unauthorized_user_cannot_access_analytics(self):
        response = self.client.get('/api/analytics/')

        self.assertEqual(response.status_code, 401)

    
    def test_application_and_history_created_successfully(self):
        user = User.objects.create_user(
            username='transactionuser',
            password='test123'
        )

        self.client.force_authenticate(user=user)

        response = self.client.post(
            '/api/',
            {
                'company': 'Google',
                'role': 'Developer',
                'status': 'APPLIED'
            },
            format='json'
        )

        self.assertEqual(response.status_code, 201)

        application = Application.objects.get(
            user=user,
            company='Google'
        )

        self.assertEqual(
            ApplicationStatusHistory.objects.filter(
                application=application
            ).count(),
            1
        )

    @patch('api.views.ApplicationStatusHistory.objects.create')
    def test_application_rolls_back_if_history_creation_fails(self, mock_create):
        user = User.objects.create_user(
            username='rollbackuser',
            password='test123'
        )

        self.client.force_authenticate(user=user)

        mock_create.side_effect = Exception('History creation failed')

        with self.assertRaises(Exception):
            self.client.post(
                '/api/',
                {
                    'company': 'Amazon',
                    'role': 'Developer',
                    'status': 'APPLIED'
                },
                format='json'
            )

        self.assertEqual(
            Application.objects.filter(
                user=user,
                company='Amazon'
            ).count(),
            0
        )
