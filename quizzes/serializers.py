from rest_framework import serializers
from .models import Quiz, Question, Choice


class QuizSerializer(serializers.ModelSerializer):
    """Serializador básico para listar quizzes"""
    class Meta:
        model = Quiz
        fields = ['id', 'title', 'description', 'created_at', 'updated_at']
        read_only_fields = ['created_at', 'updated_at']


class ChoiceSerializer(serializers.ModelSerializer):
    """Serializador para opciones de respuesta"""
    class Meta:
        model = Choice
        fields = ['id', 'text', 'is_correct']


class QuestionDetailSerializer(serializers.ModelSerializer):
    """Serializador para preguntas con sus opciones"""
    choices = ChoiceSerializer(many=True, read_only=True)
    
    class Meta:
        model = Question
        fields = ['id', 'text', 'choices']


class QuizDetailSerializer(serializers.ModelSerializer):
    """Serializador completo para un quiz con preguntas y opciones"""
    questions = QuestionDetailSerializer(many=True, read_only=True)
    questions_count = serializers.SerializerMethodField()
    
    class Meta:
        model = Quiz
        fields = [
            'id', 
            'title', 
            'description', 
            'created_at', 
            'updated_at',
            'questions', 
            'questions_count'
        ]
        read_only_fields = ['created_at', 'updated_at']
    
    def get_questions_count(self, obj):
        """Retorna el número de preguntas del quiz"""
        return obj.questions.count()


class AnswerSerializer(serializers.Serializer):
    """Serializador para validar respuestas enviadas por el usuario"""
    question_id = serializers.IntegerField()
    choice_id = serializers.IntegerField()