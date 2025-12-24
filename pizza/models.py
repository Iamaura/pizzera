from django.db import models

# Create your models here.

class Pizza(models.Model):
    """pizza our users can create."""
    name = models.CharField(max_length=50)
    date_added = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """returns a string representation of name attribute.

        Returns:
            _type_: strings
        """
        return f"{self.name}"

class Topping(models.Model):
    """
    toppings user can place on top of the pizza they create.
    """
    pizza = models.ForeignKey(Pizza, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)

    def __str__(self):
        """returns the string representation of the name attribute.

        Returns:
            _type_: string
        """
        return f"{self.name}"


