from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from apps.smart_header.models import Job, JobApplication, JobInterestArea


class JobApplicationFilterTests(TestCase):
    def setUp(self):
        user_model = get_user_model()
        user = user_model.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='test-password',
        )
        self.client.force_login(user)

        self.marketing_job = Job.objects.create(
            title='Marketing Specialist',
            location='Remote',
            experience='2',
            content='Marketing role',
        )
        self.engineering_job = Job.objects.create(
            title='Software Engineer',
            location='Remote',
            experience='3',
            content='Engineering role',
        )
        self.interest_area = JobInterestArea.objects.create(name='Project Management')
        self.marketing_application = self.create_application(
            self.marketing_job,
            'marketing@example.com',
        )
        self.create_application(self.engineering_job, 'engineering@example.com')

    def create_application(self, job, email):
        return JobApplication.objects.create(
            full_name='Applicant',
            email_address=email,
            phone_number=1234567890,
            resume=f'job-application/resumes/{email}.pdf',
            interest_area=self.interest_area,
            job=job,
        )

    def test_job_filter_shows_matching_applications_and_dynamic_job_options(self):
        response = self.client.get(
            reverse('job_applications'),
            {'job': self.marketing_job.pk},
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            list(response.context['objects']),
            [self.marketing_application],
        )
        self.assertEqual(
            list(response.context['jobs']),
            [self.marketing_job, self.engineering_job],
        )
        self.assertEqual(response.context['selected_job'], self.marketing_job)

    def test_jobs_list_links_to_applications_filtered_by_that_job(self):
        empty_job = Job.objects.create(
            title='Support Specialist',
            location='Remote',
            experience='1',
            content='Support role',
        )
        response = self.client.get(reverse('jobs'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            f'href="{reverse("job_applications")}?job={self.marketing_job.pk}"',
        )
        self.assertContains(
            response,
            '<th class="text-center">Applications</th>',
            html=True,
        )
        application_counts = {
            job.pk: job.application_count
            for job in response.context['objects']
        }
        self.assertEqual(
            application_counts,
            {
                self.marketing_job.pk: 1,
                self.engineering_job.pk: 1,
                empty_job.pk: 0,
            },
        )
        self.assertContains(
            response,
            '<span class="application-count">1</span>',
            count=2,
        )
        self.assertContains(response, '<span class="application-count">0</span>')

    def test_pagination_preserves_job_filter_and_page_size(self):
        for index in range(10):
            self.create_application(
                self.marketing_job,
                f'marketing-{index}@example.com',
            )

        response = self.client.get(
            reverse('job_applications'),
            {'job': self.marketing_job.pk, 'show_record': 10},
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            f'href="?job={self.marketing_job.pk}&amp;show_record=10&amp;page=2"',
        )

    def test_invalid_job_filter_shows_error_without_applications(self):
        response = self.client.get(reverse('job_applications'), {'job': 'invalid'})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['objects_count'], 0)
        self.assertTrue(response.context['job_filter_error'])
        self.assertContains(response, 'Invalid job filter.')
