from django.db import models
from rooms.models import Room
from users.models import CustomUser

class Reservation(models.Model):
    STATUS = [
        ('booked', 'Booked'),
        ('checked_in', 'Checked In'),
        ('checked_out', 'Checked Out'),
        ('cancelled', 'Cancelled')
    ]

    guest = models.ForeignKey(CustomUser, limit_choices_to={'role': 'guest'}, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    check_in_date = models.DateField()
    check_out_date = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS, default='booked')
    total_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def calculate_price(self):
        days = (self.check_out_date - self.check_in_date).days
        return days * self.room.price_per_night

    def save(self, *args, **kwargs):
        self.total_price = self.calculate_price()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.guest} - Room {self.room.room_number}"