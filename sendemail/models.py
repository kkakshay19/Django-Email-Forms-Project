from django.db import models

# Create your models here.

class ContactSubmission(models.Model):
    email = models.EmailField(max_length=254)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)
    is_responded = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Contact Submission'
        verbose_name_plural = 'Contact Submissions'
    
    def __str__(self):
        return f"{self.email} - {self.subject} ({self.created_at.strftime('%Y-%m-%d %H:%M')})"
    
    def get_short_message(self):
        """Return first 100 characters of message"""
        return self.message[:100] + '...' if len(self.message) > 100 else self.message
