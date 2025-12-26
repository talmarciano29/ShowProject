from django.db import models

class Artist(models.Model):
    aName = models.CharField(max_length=100, primary_key=True)
    mID = models.IntegerField()
    contractYears = models.IntegerField()

    def __str__(self):
        return self.aName


class Show(models.Model):
    sID = models.IntegerField(primary_key=True)
    vID = models.IntegerField()
    sDate = models.DateField()
    aName = models.ForeignKey(Artist, on_delete=models.CASCADE)
    mID = models.IntegerField()
    ticksSold = models.IntegerField()

    def __str__(self):
        return f"Show {self.sID} - {self.sDate}"
