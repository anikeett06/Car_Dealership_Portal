"""Populate the database with Indian-market car and dealer data."""
from django.core.management.base import BaseCommand, CommandError
from django.contrib.auth.models import User
from django.db import transaction

from djangoapp.models import CarMake, CarModel, Dealer, Review


CAR_MAKES_DATA = [
    {'name': 'Maruti Suzuki', 'description': 'Passenger car brand sold in India'},
    {'name': 'Hyundai', 'description': 'Passenger car brand sold in India'},
    {'name': 'Tata Motors', 'description': 'Indian passenger vehicle manufacturer'},
    {'name': 'Mahindra', 'description': 'Indian passenger vehicle manufacturer'},
    {'name': 'Kia', 'description': 'Passenger car brand sold in India'},
    {'name': 'Toyota', 'description': 'Passenger car brand sold in India'},
    {'name': 'Honda', 'description': 'Passenger car brand sold in India'},
    {'name': 'Renault', 'description': 'Passenger car brand sold in India'},
]

CAR_MODELS_DATA = [
    ('Maruti Suzuki', 'Swift', 'Hatchback'),
    ('Maruti Suzuki', 'Baleno', 'Hatchback'),
    ('Maruti Suzuki', 'Brezza', 'SUV'),
    ('Hyundai', 'Creta', 'SUV'),
    ('Hyundai', 'i20', 'Hatchback'),
    ('Tata Motors', 'Nexon', 'SUV'),
    ('Tata Motors', 'Punch', 'SUV'),
    ('Tata Motors', 'Tiago', 'Hatchback'),
    ('Mahindra', 'Scorpio-N', 'SUV'),
    ('Mahindra', 'XUV700', 'SUV'),
    ('Kia', 'Seltos', 'SUV'),
    ('Kia', 'Sonet', 'SUV'),
    ('Toyota', 'Innova Hycross', 'SUV'),
    ('Toyota', 'Fortuner', 'SUV'),
    ('Honda', 'City', 'Sedan'),
    ('Honda', 'Elevate', 'SUV'),
    ('Renault', 'Kwid', 'Hatchback'),
    ('Renault', 'Kiger', 'SUV'),
]

DEALERS_DATA = [
    {
        'name': 'Tata Motors - Garve, Wakdewadi',
        'address': 'SN 3, Mayfair Towers, Sphurti Society, Old Mumbai Pune Highway',
        'city': 'Pune',
        'state': 'Maharashtra',
        'zip_code': '411005',
        'phone': '+919167069876',
        'website': 'https://dealer-locator.cars.tatamotors.com/tata-motors-cars-showroom-garve-wakdewadi-car-dealer-wakdewadi-pune-123155/Home',
    },
    {
        'name': 'Tata Motors - Garve, Tathawade',
        'address': 'S No 129/23/1, Tathawade',
        'city': 'Pune',
        'state': 'Maharashtra',
        'zip_code': '411033',
        'phone': '+918291058549',
        'website': 'https://dealer-locator.cars.tatamotors.com/tata-motors-cars-showroom-garve-tathawade-car-dealer-tathawade-pune-123157/Home',
    },
    {
        'name': 'Tata Motors - Shaw Tata, Shankar Seth Road',
        'address': 'Grace Platina, Shankar Sheth Road',
        'city': 'Pune',
        'state': 'Maharashtra',
        'zip_code': '411042',
        'phone': '+918291137930',
        'website': 'https://dealer-locator.cars.tatamotors.com/tata-motors-cars-showroom-shaw-tata-shankar-seth-road-car-dealer-shankar-sheth-road-pune-371540/Home',
    },
    {
        'name': 'Tata Motors - Puneet Cars, Malad',
        'address': 'Charmurthy Compound, Link Road, Chincholi Bunder, Malad',
        'city': 'Mumbai',
        'state': 'Maharashtra',
        'zip_code': '400067',
        'phone': '+919619137936',
        'website': 'https://dealer-locator.cars.tatamotors.com/tata-motors-cars-showroom-puneet-cars-malad-car-dealer-malad-mumbai-180937/Home',
    },
    {
        'name': 'Tata Motors - Cargo Motors Ahmedabad, Maninagar',
        'address': 'No G2, The Arena, Eka Club, Kankaria Lake, Maninagar',
        'city': 'Ahmedabad',
        'state': 'Gujarat',
        'zip_code': '380002',
        'phone': '+918291098452',
        'website': 'https://dealer-locator.cars.tatamotors.com/tata-cars-showroom-cargo-motors-ahmedabad-private-limited-maninagar-car-dealer-maninagar-ahmedabad-128242/Home',
    },
    {
        'name': 'Tata Motors - Pramukh Tata, Udhna Magdalla Road',
        'address': 'Plot No 409/27A, Umiya Nagar Society, Udhna Magdalla Road',
        'city': 'Surat',
        'state': 'Gujarat',
        'zip_code': '394210',
        'phone': '+917506004762',
        'website': 'https://dealer-locator.cars.tatamotors.com/tata-cars-showroom-pramukh-tata-udhna-magdalla-road-car-dealer-udhna-magdalla-road-surat-77062/Home',
    },
    {
        'name': 'Tata Motors - SP Vehicles, Fatehganj',
        'address': 'No 13, Plot No 177, Paiki TP, Chhani Road, Fatehganj',
        'city': 'Vadodara',
        'state': 'Gujarat',
        'zip_code': '390002',
        'phone': '+917506006022',
        'website': 'https://dealer-locator.cars.tatamotors.com/tata-cars-showroom-sp-vehicles-fatehganj-car-dealer-fatehganj-vadodara-81028/Home',
    },
    {
        'name': 'Tata Motors - Gokul Cars, Gondal Highway',
        'address': 'Survey No 149, Plot No 2, NH 8B, Gondal Highway',
        'city': 'Rajkot',
        'state': 'Gujarat',
        'zip_code': '360004',
        'phone': '+918291206368',
        'website': 'https://dealer-locator.cars.tatamotors.com/tata-cars-showroom-gokul-cars-gondal-highway-car-dealer-gondal-highway-rajkot-77206/Home',
    },
    {
        'name': 'Tata Motors - KHT Motors, Bengaluru',
        'address': 'No 44, Industrial Suburb Service Road, Tumkur Road, Yeshwanthpur',
        'city': 'Bengaluru',
        'state': 'Karnataka',
        'zip_code': '560022',
        'phone': '+919619807701',
        'website': 'https://dealer-locator.cars.tatamotors.com/tata-cars-showroom-kht-motors-bengaluru-car-dealer-bengaluru-bengaluru-609512/Home',
    },
    {
        'name': 'Tata Motors - Bellad Enterprises, Bommasandra',
        'address': 'Ward No 08, 235/6, Attibele, Hobli, Bommasandra Industrial Area',
        'city': 'Bengaluru',
        'state': 'Karnataka',
        'zip_code': '560099',
        'phone': '+919167136313',
        'website': 'https://dealer-locator.cars.tatamotors.com/tata-cars-showroom-bellad-enterprises-pvt-ltd-bommasandra-car-dealer-bommasandra-indl-area-bengaluru-327691/Home',
    },
    {
        'name': 'Tata Motors - Urs Cars, Hinkal',
        'address': 'No 198/1, Kasaba Hobli, Hunsur Road, Hinkal',
        'city': 'Mysore',
        'state': 'Karnataka',
        'zip_code': '570057',
        'phone': '+918879085674',
        'website': 'https://dealer-locator.cars.tatamotors.com/tata-cars-showroom-urs-cars-hinkal-car-dealer-hinkal-mysore-261258/Home',
    },
    {
        'name': 'Tata Motors - Urs Kar, Krishnamurthy Puram',
        'address': 'CH 11, New Kantharaj Urs Road, Krishnamurthy Puram',
        'city': 'Mysore',
        'state': 'Karnataka',
        'zip_code': '570004',
        'phone': '+917045208725',
        'website': 'https://dealer-locator.cars.tatamotors.com/tata-cars-showroom-urs-kar-krishnamurthy-puram-car-dealer-krishnamurthy-puram-mysore-76855/Home',
    },
    {
        'name': 'Tata Motors - Tafe Access, Anna Salai',
        'address': 'No 803, Addisons Building, Anna Salai',
        'city': 'Chennai',
        'state': 'Tamil Nadu',
        'zip_code': '600002',
        'phone': '+917045214937',
        'website': 'https://dealer-locator.cars.tatamotors.com/tata-cars-showroom-tafe-access-anna-salai-car-dealer-anna-salai-chennai-77074/Home',
    },
    {
        'name': 'Tata Motors - Sree Gokulam Motors, T Nagar',
        'address': 'Door No 1, Ground Floor, Apsaras, Sambandam Street, T Nagar',
        'city': 'Chennai',
        'state': 'Tamil Nadu',
        'zip_code': '600017',
        'phone': '+918879156749',
        'website': 'https://dealer-locator.cars.tatamotors.com/tata-cars-showroom-sree-gokulam-motors-t-nagar-car-dealer-t-nagar-chennai-114309/Home',
    },
    {
        'name': 'Tata Motors - Lakshmi, Guindy',
        'address': 'No 42, Velachery Road, Guindy',
        'city': 'Chennai',
        'state': 'Tamil Nadu',
        'zip_code': '600032',
        'phone': '+918291615665',
        'website': 'https://dealer-locator.cars.tatamotors.com/tata-cars-showroom-lakshmi-guindy-car-dealer-guindy-chennai-100334/Home',
    },
    {
        'name': 'Tata Motors - Lakshmi, Ekkatuthangal',
        'address': 'TS No 130/1 Kundhavi, 14/1, Jawaharlal Nehru Road, Ekkatuthangal',
        'city': 'Chennai',
        'state': 'Tamil Nadu',
        'zip_code': '600032',
        'phone': '+918879157627',
        'website': 'https://dealer-locator.cars.tatamotors.com/tata-cars-showroom-lakshmi-ekkatuthangal-car-dealer-ekkathuthangal-chennai-108448/Home',
    },
    {
        'name': 'Tata Motors - Kamu Motors, Panjim',
        'address': 'Ground Floor, B R Commercial Centre, Caculo Enclave',
        'city': 'Panaji',
        'state': 'Goa',
        'zip_code': '403001',
        'phone': '+919167307958',
        'website': 'https://dealer-locator.cars.tatamotors.com/tata-motors-cars-showroom-kamu-motors-panjim-car-dealer-caculo-enclave-panaji-147770/Home',
    },
    {
        'name': 'Tata Motors - Kamu Motors, Margao',
        'address': 'Shop No 5, Cross Roads, Arlem Junction, Fatorda',
        'city': 'Margao',
        'state': 'Goa',
        'zip_code': '403601',
        'phone': '+918291049502',
        'website': 'https://dealer-locator.cars.tatamotors.com/tata-cars-showroom-kamu-motors-margao-car-dealer-margao-margao-147769/Home',
    },
    {
        'name': 'Tata Motors - Kamu Motors, Ponda',
        'address': 'Shop No 3/6, Aguiar Building, Dhavali',
        'city': 'Ponda',
        'state': 'Goa',
        'zip_code': '403401',
        'phone': '+918291299152',
        'website': 'https://dealer-locator.cars.tatamotors.com/tata-cars-showroom-kamu-motors-ponda-car-dealer-dhavali-ponda-127537/Home',
    },
    {
        'name': 'Tata Motors - Durga Motors, Vasco',
        'address': 'Shop No 1, Valerie Nash Heights, Mormugao',
        'city': 'Vasco',
        'state': 'Goa',
        'zip_code': '403711',
        'phone': '+919619151672',
        'website': 'https://dealer-locator.cars.tatamotors.com/tata-cars-showroom-durga-motors-vasco-car-dealer-vasco-south-goa-344523/Home',
    },
]

LEGACY_DEALER_NAMES = [
    'Best Motors Inc',
    'Elite Auto Sales',
    'Quality Cars',
    'Premier Auto Group',
]

LEGACY_DEMO_REVIEWS = [
    'Fantastic services and great customer support! Highly recommended.',
    'Great experience, very helpful staff.',
    'Excellent dealership with a wide selection of vehicles.',
]

LEGACY_CAR_MODELS = [
    ('Toyota', 'Camry', 2023),
    ('Toyota', 'RAV4', 2023),
    ('Toyota', 'Corolla', 2023),
    ('Honda', 'Civic', 2023),
    ('Honda', 'CR-V', 2023),
    ('Honda', 'Accord', 2023),
    ('Ford', 'F-150', 2023),
    ('Ford', 'Mustang', 2023),
    ('Chevrolet', 'Silverado', 2023),
    ('BMW', '3 Series', 2023),
]

LEGACY_CAR_MAKES = [
    'Toyota',
    'Honda',
    'Ford',
    'Chevrolet',
    'BMW',
    'Mercedes-Benz',
    'Nissan',
    'Volkswagen',
]


class Command(BaseCommand):
    help = 'Replace the sample catalog with Indian car and verified dealer data'

    def handle(self, *args, **kwargs):
        with transaction.atomic():
            self._remove_legacy_dealers()
            self._remove_legacy_car_models()
            self._populate_car_catalog()
            self._populate_dealers()
            self._populate_users()

        self.stdout.write(self.style.SUCCESS('Indian market data populated successfully.'))

    def _remove_legacy_dealers(self):
        legacy_dealers = Dealer.objects.filter(name__in=LEGACY_DEALER_NAMES)
        unexpected_reviews = Review.objects.filter(dealer__in=legacy_dealers).exclude(
            review_text__in=LEGACY_DEMO_REVIEWS
        )
        if unexpected_reviews.exists():
            raise CommandError(
                'Legacy sample dealers have non-demo reviews. Remove or reassign those '
                'reviews before replacing the sample dealer records.'
            )

        Review.objects.filter(
            dealer__in=legacy_dealers,
            review_text__in=LEGACY_DEMO_REVIEWS,
        ).delete()
        legacy_dealers.delete()

    def _remove_legacy_car_models(self):
        for make_name, model_name, year in LEGACY_CAR_MODELS:
            make = CarMake.objects.filter(name=make_name).first()
            if make:
                CarModel.objects.filter(make=make, name=model_name, year=year).delete()

        retained_make_names = {make['name'] for make in CAR_MAKES_DATA}
        obsolete_makes = CarMake.objects.filter(name__in=LEGACY_CAR_MAKES).exclude(
            name__in=retained_make_names
        )
        for make in obsolete_makes:
            if not make.models.exists():
                make.delete()

    def _populate_car_catalog(self):
        for make_data in CAR_MAKES_DATA:
            make, _ = CarMake.objects.update_or_create(
                name=make_data['name'],
                defaults={'description': make_data['description']},
            )
            for model_make, model_name, car_type in CAR_MODELS_DATA:
                if model_make != make.name:
                    continue
                CarModel.objects.update_or_create(
                    make=make,
                    name=model_name,
                    year=2025,
                    defaults={'car_type': car_type},
                )

    def _populate_dealers(self):
        for dealer_data in DEALERS_DATA:
            name = dealer_data['name']
            city = dealer_data['city']
            state = dealer_data['state']
            defaults = {
                key: value
                for key, value in dealer_data.items()
                if key not in ('name', 'city', 'state')
            }
            defaults.update({
                'city': city,
                'state': state,
                'email': '',
                'short_desc': "Tata Motors showroom listed in the manufacturer's official dealer locator.",
                'full_desc': (
                    "This Tata Motors showroom is listed in the manufacturer's official "
                    "dealer locator. Contact the dealer to confirm current availability, "
                    "hours, and services."
                ),
            })
            Dealer.objects.update_or_create(
                name=name,
                defaults=defaults,
            )

    def _populate_users(self):
        users_data = [
            {
                'username': 'testuser',
                'email': 'testuser@example.com',
                'first_name': 'Test',
                'last_name': 'User',
                'password': 'testpass123',
            },
            {
                'username': 'john_doe',
                'email': 'john@example.com',
                'first_name': 'John',
                'last_name': 'Doe',
                'password': 'password123',
            },
            {
                'username': 'jane_smith',
                'email': 'jane@example.com',
                'first_name': 'Jane',
                'last_name': 'Smith',
                'password': 'password123',
            },
        ]
        for user_data in users_data:
            if not User.objects.filter(username=user_data['username']).exists():
                User.objects.create_user(**user_data)
