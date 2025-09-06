from django.db import models
from django.contrib.auth.models import User

class Calculation(models.Model):
    input_1 = models.DecimalField(max_digits=19, decimal_places=10, default=0)
    input_2 = models.DecimalField(max_digits=19, decimal_places=10, default=0)
    operation = models.CharField(max_length=10, choices=[
        ('add', 'Addition'),
        ('subtract', 'Subtraction'),
        ('multiply', 'Multiplication'),
        ('divide', 'Division'),
    ])
    result = models.DecimalField(max_digits=19, decimal_places=10, blank=True, null=True)
    error = models.CharField(max_length=255, blank=True, null=True)

    def save(self, *args, **kwargs):
        try:
            if self.operation == 'add':
                self.result = self.input_1 + self.input_2
            elif self.operation == 'subtract':
                self.result = self.input_1 - self.input_2
            elif self.operation == 'multiply':
                self.result = self.input_1 * self.input_2
            elif self.operation == 'divide':
                if self.input_2 == 0:
                    raise ValueError("Division by zero is not allowed.")
                self.result = self.input_1 / self.input_2
            self.error = None
        except ValueError as e:
            self.result = None
            self.error = str(e)
        except Exception as e:
            self.result = None
            self.error = "An unexpected error occurred."
        super(Calculation, self).save(*args, **kwargs)

    def __str__(self):
        return f"{self.input_1} {self.operation} {self.input_2} = {self.result if self.result is not None else 'Error'}"