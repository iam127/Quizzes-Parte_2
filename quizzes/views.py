from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Quiz, Question, Choice
from .serializers import (
    QuizSerializer, 
    QuizDetailSerializer, 
    AnswerSerializer
)


class QuizViewSet(viewsets.ModelViewSet):
    """
    ViewSet completo para Quiz con operaciones CRUD y validación
    
    Endpoints automáticos:
    - GET /api/v1/quizzes/ - Listar todos
    - POST /api/v1/quizzes/ - Crear nuevo
    - GET /api/v1/quizzes/{id}/ - Obtener uno específico
    - PUT /api/v1/quizzes/{id}/ - Actualizar completo
    - PATCH /api/v1/quizzes/{id}/ - Actualizar parcial
    - DELETE /api/v1/quizzes/{id}/ - Eliminar
    
    Endpoint personalizado:
    - POST /api/v1/quizzes/{id}/validate/ - Validar respuestas
    """
    queryset = Quiz.objects.all()
    
    def get_serializer_class(self):
        """
        Retorna el serializador apropiado según la acción
        - retrieve: Serializador detallado con preguntas
        - list/create/update: Serializador básico
        """
        if self.action == 'retrieve':
            return QuizDetailSerializer
        return QuizSerializer
    
    @action(detail=True, methods=['post'])
    def validate(self, request, pk=None):
        """
        Valida las respuestas enviadas para un quiz
        
        Body esperado:
        {
            "answers": [
                {"question_id": 1, "choice_id": 1},
                {"question_id": 2, "choice_id": 4}
            ]
        }
        
        Retorna:
        - Puntaje obtenido
        - Porcentaje de aciertos
        - Calificación con emoji
        - Detalle de cada respuesta
        """
        quiz = self.get_object()
        
        # Validar formato de datos
        serializer = AnswerSerializer(
            data=request.data.get('answers', []), 
            many=True
        )
        
        if not serializer.is_valid():
            return Response(
                serializer.errors, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Procesar respuestas
        answers = serializer.validated_data
        results = []
        
        for answer in answers:
            question_id = answer['question_id']
            choice_id = answer['choice_id']
            
            try:
                # Verificar que la pregunta pertenezca al quiz
                question = Question.objects.get(id=question_id, quiz=quiz)
                # Verificar que la opción pertenezca a la pregunta
                choice = Choice.objects.get(id=choice_id, question=question)
                
                results.append({
                    'question_id': question_id,
                    'choice_id': choice_id,
                    'correct': choice.is_correct,
                    'question_text': question.text,
                    'choice_text': choice.text
                })
                
            except Question.DoesNotExist:
                results.append({
                    'question_id': question_id,
                    'error': 'Pregunta no encontrada o no pertenece a este quiz ❌'
                })
            except Choice.DoesNotExist:
                results.append({
                    'question_id': question_id,
                    'choice_id': choice_id,
                    'error': 'Opción no encontrada o no pertenece a esta pregunta ❌'
                })
        
        # Calcular puntuación
        correct_answers = sum(1 for r in results if r.get('correct', False))
        total_answers = len(results)
        percentage = int((correct_answers / total_answers) * 100) if total_answers else 0
        
        # Asignar calificación
        if percentage >= 80:
            grade = '🏆 Excelente'
        elif percentage >= 60:
            grade = '👍 Bien'
        else:
            grade = '📚 Sigue practicando'
        
        return Response({
            'quiz_id': quiz.id,
            'quiz_title': quiz.title,
            'score': f"{correct_answers}/{total_answers}",
            'percentage': percentage,
            'grade': grade,
            'results': results
        })