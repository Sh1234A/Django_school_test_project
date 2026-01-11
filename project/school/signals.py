from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import Student, Teacher, Course, ActivityLog


def get_current_counts():
    #Get current counts of students, teachers, and courses
    return {
        'student_count': Student.objects.filter(is_active=True).count(),
        'teacher_count': Teacher.objects.filter(is_active=True).count(),
        'course_count': Course.objects.filter(is_active=True).count(),
    }


# Student signals
@receiver(post_save, sender=Student)
def log_student_create(sender, instance, created, **kwargs):
    if created:
        counts = get_current_counts()
        ActivityLog.objects.create(
            model_type='student',
            action='add',
            object_name=f"{instance.first_name} {instance.last_name}",
            **counts
        )


@receiver(post_delete, sender=Student)
def log_student_delete(sender, instance, **kwargs):
    counts = get_current_counts()
    ActivityLog.objects.create(
        model_type='student',
        action='delete',
        object_name=f"{instance.first_name} {instance.last_name}",
        **counts
    )


# Teacher signals
@receiver(post_save, sender=Teacher)
def log_teacher_create(sender, instance, created, **kwargs):
    if created:
        counts = get_current_counts()
        ActivityLog.objects.create(
            model_type='teacher',
            action='add',
            object_name=f"{instance.first_name} {instance.last_name}",
            **counts
        )


@receiver(post_delete, sender=Teacher)
def log_teacher_delete(sender, instance, **kwargs):
    counts = get_current_counts()
    ActivityLog.objects.create(
        model_type='teacher',
        action='delete',
        object_name=f"{instance.first_name} {instance.last_name}",
        **counts
    )


# Course signals
@receiver(post_save, sender=Course)
def log_course_create(sender, instance, created, **kwargs):
    if created:
        counts = get_current_counts()
        ActivityLog.objects.create(
            model_type='course',
            action='add',
            object_name=instance.name,
            **counts
        )


@receiver(post_delete, sender=Course)
def log_course_delete(sender, instance, **kwargs):
    counts = get_current_counts()
    ActivityLog.objects.create(
        model_type='course',
        action='delete',
        object_name=instance.name,
        **counts
    )
