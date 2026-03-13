from django.db import models
from django.utils.translation import gettext_lazy as _


class Tasks(models.Model):
    class DayChoices(models.TextChoices):
        DAY1 = "day1", _("Day 1")
        DAY2 = "day2", _("Day 2")
        DAY3 = "day3", _("Day 3")
        DAY4 = "day4", _("Day 4")
        DAY5 = "day5", _("Day 5")
        
    task = models.TextField(null=True, blank=True)
    day = models.CharField(max_length=10, choices=DayChoices.choices,default=DayChoices.DAY1,unique=True)
    
    def __str__(self):
        """mark it by task name and the translated day"""
        return f"{self.task} - {self.get_day_display()}"
    
