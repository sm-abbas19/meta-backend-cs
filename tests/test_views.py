from django.test import TestCase
from restaurant.models import Menu
from restaurant.serializers import MenuSerializer
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status


class MenuViewTest(TestCase):
    def setUp(self):
        # Add test instances of the Menu model
        Menu.objects.create(Title="Pizza", Price=12.99, Inventory=50)
        Menu.objects.create(Title="Burger", Price=8.99, Inventory=30)
        Menu.objects.create(Title="Pasta", Price=10.99, Inventory=40)

    def test_getall(self):
        # Create API client
        client = APIClient()
        
        # Retrieve all Menu objects from the API endpoint
        response = client.get('/restaurant/menu/')
        
        # Retrieve all Menu objects from the database
        menus = Menu.objects.all()
        
        # Serialize the data
        serializer = MenuSerializer(menus, many=True)
        
        # Assert that the response status is 200 OK
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Assert that the serialized data equals the response data
        self.assertEqual(response.data, serializer.data)
