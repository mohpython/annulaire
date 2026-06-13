from django.test import TestCase
from django.urls import reverse
from .models import Contact

class ContactModelTest(TestCase):
    def setUp(self):
        self.contact = Contact.objects.create(
            first_name="Jean",
            last_name="Dupont",
            email="jean.dupont@example.com",
            phone="0600000000",
            company="Google",
            job_title="Ingénieur",
            category="work",
            notes="Notes test."
        )

    def test_contact_str(self):
        self.assertEqual(str(self.contact), "Jean Dupont")

    def test_contact_initials(self):
        self.assertEqual(self.contact.initials, "JD")

    def test_contact_default_avatar_color(self):
        self.assertTrue(len(self.contact.avatar_color) > 0)

class ContactViewsTest(TestCase):
    def setUp(self):
        self.contact_work = Contact.objects.create(
            first_name="Alice",
            last_name="Martin",
            email="alice@work.com",
            phone="0611111111",
            category="work"
        )
        self.contact_family = Contact.objects.create(
            first_name="Bob",
            last_name="Martin",
            email="bob@family.com",
            phone="0622222222",
            category="family"
        )

    def test_contact_list_view(self):
        response = self.client.get(reverse('contact_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Alice Martin")
        self.assertContains(response, "Bob Martin")

    def test_contact_list_search(self):
        response = self.client.get(reverse('contact_list') + '?q=Alice')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Alice Martin")
        self.assertNotContains(response, "Bob Martin")

    def test_contact_list_category_filter(self):
        response = self.client.get(reverse('contact_list') + '?category=family')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Bob Martin")
        self.assertNotContains(response, "Alice Martin")

    def test_contact_create_view(self):
        # GET request
        response = self.client.get(reverse('contact_create'))
        self.assertEqual(response.status_code, 200)
        
        # POST request
        data = {
            'first_name': 'Charlie',
            'last_name': 'Durand',
            'phone': '0633333333',
            'category': 'friends',
        }
        response = self.client.post(reverse('contact_create'), data)
        self.assertEqual(response.status_code, 302) # Redirect
        self.assertTrue(Contact.objects.filter(first_name='Charlie').exists())

    def test_contact_update_view(self):
        response = self.client.get(reverse('contact_update', args=[self.contact_work.id]))
        self.assertEqual(response.status_code, 200)
        
        data = {
            'first_name': 'Alice Updated',
            'last_name': 'Martin',
            'phone': '0611111111',
            'category': 'work',
        }
        response = self.client.post(reverse('contact_update', args=[self.contact_work.id]), data)
        self.assertEqual(response.status_code, 302)
        self.contact_work.refresh_from_db()
        self.assertEqual(self.contact_work.first_name, 'Alice Updated')

    def test_contact_delete_view(self):
        # GET request
        response = self.client.get(reverse('contact_delete', args=[self.contact_work.id]))
        self.assertEqual(response.status_code, 200)
        
        # POST request
        response = self.client.post(reverse('contact_delete', args=[self.contact_work.id]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Contact.objects.filter(id=self.contact_work.id).exists())
