from io import StringIO

from django.test import TestCase
from django.contrib.auth.models import User
from django.core.management import call_command
from django.core.management.base import CommandError
from .models import CarMake, CarModel, Dealer, Review


class CarMakeTestCase(TestCase):
    def setUp(self):
        CarMake.objects.create(name="Toyota", description="Japanese automobile manufacturer")

    def test_car_make_creation(self):
        toyota = CarMake.objects.get(name="Toyota")
        self.assertEqual(toyota.description, "Japanese automobile manufacturer")


class DealerTestCase(TestCase):
    def setUp(self):
        Dealer.objects.create(
            name="Test Motors",
            address="123 Test St",
            city="Test City",
            state="Test State",
            zip_code="12345",
            phone="123-456-7890",
            email="test@testmotors.com"
        )

    def test_dealer_creation(self):
        dealer = Dealer.objects.get(name="Test Motors")
        self.assertEqual(dealer.city, "Test City")
        self.assertEqual(dealer.state, "Test State")


class ReviewTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="testuser", password="testpass")
        self.dealer = Dealer.objects.create(
            name="Test Motors",
            address="123 Test St",
            city="Test City",
            state="Test State",
            zip_code="12345",
            phone="123-456-7890",
            email="test@testmotors.com"
        )

    def test_review_creation(self):
        review = Review.objects.create(
            dealer=self.dealer,
            customer=self.user,
            purchase=True,
            review_text="Great service!",
            sentiment="positive"
        )
        self.assertEqual(review.sentiment, "positive")
        self.assertTrue(review.purchase)


class PopulateDataCommandTestCase(TestCase):
    def test_replaces_legacy_sample_data_idempotently(self):
        user = User.objects.create_user(username='legacy_user', password='testpass')
        dealer = Dealer.objects.create(
            name='Elite Auto Sales',
            address='456 Oak Avenue',
            city='Kansas City',
            state='Kansas',
            zip_code='66101',
            phone='(913) 555-0200',
            email='sales@eliteauto.com',
        )
        Review.objects.create(
            dealer=dealer,
            customer=user,
            review_text='Great experience, very helpful staff.',
            sentiment='positive',
        )
        make = CarMake.objects.create(name='Toyota')
        CarModel.objects.create(
            make=make,
            name='Camry',
            car_type='Sedan',
            year=2023,
        )

        call_command('populate_data', stdout=StringIO())

        self.assertEqual(Dealer.objects.count(), 20)
        for state in ('Maharashtra', 'Gujarat', 'Karnataka', 'Tamil Nadu', 'Goa'):
            self.assertEqual(Dealer.objects.filter(state=state).count(), 4)
        self.assertFalse(Review.objects.exists())
        self.assertFalse(CarModel.objects.filter(name='Camry').exists())
        self.assertEqual(CarMake.objects.count(), 8)

        call_command('populate_data', stdout=StringIO())

        self.assertEqual(Dealer.objects.count(), 20)
        self.assertEqual(CarModel.objects.count(), 18)

    def test_preserves_non_demo_reviews_on_legacy_dealers(self):
        user = User.objects.create_user(username='customer', password='testpass')
        dealer = Dealer.objects.create(
            name='Elite Auto Sales',
            address='456 Oak Avenue',
            city='Kansas City',
            state='Kansas',
            zip_code='66101',
            phone='(913) 555-0200',
            email='sales@eliteauto.com',
        )
        review = Review.objects.create(
            dealer=dealer,
            customer=user,
            review_text='A customer-written review',
            sentiment='neutral',
        )

        with self.assertRaises(CommandError):
            call_command('populate_data', stdout=StringIO())

        self.assertTrue(Dealer.objects.filter(pk=dealer.pk).exists())
        self.assertTrue(Review.objects.filter(pk=review.pk).exists())
        self.assertFalse(CarMake.objects.exists())
