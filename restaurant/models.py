from django.db import models

# Create your models here.

# Based on the Booking table image: ID (Primary Key), Name, No_of_guests, BookingDate
class Booking(models.Model):
    # ID is created automatically by Django as an AutoField (int)
    Name = models.CharField(max_length=255)
    No_of_guests = models.IntegerField()  # Matches int(6)
    BookingDate = models.DateTimeField()

    def __str__(self):
        return f"{self.Name} - {self.BookingDate}"


# Based on the Menu table image: ID (Primary Key), Title, Price, Inventory
class Menu(models.Model):
    Title = models.CharField(max_length=255)
    # decimal(10,2) means 10 digits total, 2 after the decimal point
    Price = models.DecimalField(max_digits=10, decimal_places=2)
    Inventory = models.IntegerField()  # Matches int(5)

    def __str__(self):
        return f"{self.Title} : {str(self.Price)}"
