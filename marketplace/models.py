class Profile(models.Model):
    ROLE_CHOICES = [
        ("freelancer", "Freelancer"),
        ("client", "Client")
    ]

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile"
    )

    role = models.CharField(max_length=12, choices=ROLE_CHOICES)
    skills = models.CharField(max_length=500, blank=True)
    bio = models.TextField(blank=True)

    profile_photo = models.URLField(blank=True)
    location = models.CharField(max_length=150, blank=True)
    portfolio_link = models.URLField(blank=True)
    github_link = models.URLField(blank=True)
    linkedin_link = models.URLField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} ({self.role})"
