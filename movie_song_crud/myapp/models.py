from django.db import models

# Create your models here.


class Movie(models.Model):

    LANGUAGE_OPTIONS =(

        ("Malayalam","Malayalam"),
        ("Tamil","Tamil"),
        ("Hindi","Hindi")

    )


    title = models.CharField(max_length=200)

    year = models.CharField(max_length=200)

    actor = models.CharField(max_length=200)

    
    language = models.CharField(
        max_length=200,
        choices=LANGUAGE_OPTIONS,
        default="Malayalam"

)
    
    rating = models.FloatField()

    runtime = models.PositiveIntegerField()
    
    def __str__(self):
        return self.title


class Song(models.Model):

    title = models.CharField(max_length=200)
    
    track_no = models.IntegerField()

    singer = models.CharField(max_length=200)

    language = models.CharField(max_length=100)

    movie = models.ForeignKey(Movie,on_delete=models.CASCADE,related_name="songs")

    def __str__(self):
        return self.title