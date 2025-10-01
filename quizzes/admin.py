from django.contrib import admin
from .models import Quiz, Question, Choice


class ChoiceInline(admin.TabularInline):
    """Permite editar opciones directamente desde la pregunta"""
    model = Choice
    extra = 4
    fields = ['text', 'is_correct']


class QuestionInline(admin.TabularInline):
    """Permite editar preguntas directamente desde el quiz"""
    model = Question
    extra = 2
    fields = ['text']
    show_change_link = True


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    """Panel de administración para Quiz"""
    list_display = ['title', 'questions_count', 'created_at', 'updated_at']
    list_filter = ['created_at', 'updated_at']
    search_fields = ['title', 'description']
    readonly_fields = ['created_at', 'updated_at']
    inlines = [QuestionInline]
    
    fieldsets = (
        ('Información General', {
            'fields': ('title', 'description')
        }),
        ('Fechas', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def questions_count(self, obj):
        """Muestra el número de preguntas"""
        return obj.questions.count()
    questions_count.short_description = '📝 Preguntas'


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    """Panel de administración para Preguntas"""
    list_display = ['text_preview', 'quiz', 'choices_count', 'created_at']
    list_filter = ['quiz', 'created_at']
    search_fields = ['text', 'quiz__title']
    readonly_fields = ['created_at']
    inlines = [ChoiceInline]
    
    fieldsets = (
        ('Pregunta', {
            'fields': ('quiz', 'text')
        }),
        ('Información', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    def text_preview(self, obj):
        """Muestra una vista previa del texto de la pregunta"""
        return obj.text[:50] + "..." if len(obj.text) > 50 else obj.text
    text_preview.short_description = '❓ Pregunta'
    
    def choices_count(self, obj):
        """Muestra el número de opciones"""
        return obj.choices.count()
    choices_count.short_description = '✅ Opciones'


@admin.register(Choice)
class ChoiceAdmin(admin.ModelAdmin):
    """Panel de administración para Opciones"""
    list_display = ['text', 'question_preview', 'is_correct', 'status_icon']
    list_filter = ['is_correct', 'question__quiz']
    search_fields = ['text', 'question__text']
    
    fieldsets = (
        ('Opción', {
            'fields': ('question', 'text', 'is_correct')
        }),
    )
    
    def question_preview(self, obj):
        """Muestra una vista previa de la pregunta"""
        text = obj.question.text
        return text[:30] + "..." if len(text) > 30 else text
    question_preview.short_description = '❓ Pregunta'
    
    def status_icon(self, obj):
        """Muestra un icono visual del estado"""
        return '✅' if obj.is_correct else '❌'
    status_icon.short_description = 'Estado'