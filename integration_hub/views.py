from rest_framework.decorators import api_view
from rest_framework.response import Response
from student_app.models import Student
from library_app.models import LibraryRecord
from payment_app.models import Payment

@api_view(['GET'])
def student_full_profile(request, student_id):
    """
    Integration Hub: Consolidates data from Student, Library, and Payment apps.
    Demonstrates: Request-Response, Message Routing, Data Transformation patterns.
    """
    try:
        # 1. Request-Response: Fetch student info
        student = Student.objects.get(student_id=student_id)
    except Student.DoesNotExist:
        return Response({'error': 'Student not found'}, status=404)

    # 2. Message Routing: Route to Library system
    try:
        library = LibraryRecord.objects.get(student_id=student_id)
        library_data = {
            'has_fines': library.has_fines,
            'amount_due': str(library.amount_due),
        }
    except LibraryRecord.DoesNotExist:
        library_data = {'has_fines': False, 'amount_due': '0.00'}

    # 3. Message Routing: Route to Payment system
    payments = Payment.objects.filter(student_id=student_id)
    total_paid = sum(p.amount_paid for p in payments)

    # 4. Data Transformation: Standardize and merge all data into one response
    consolidated = {
        'student_id': student.student_id,
        'name': student.name,
        'course': student.course,
        'email': student.email,
        'library_status': library_data,
        'payment_summary': {
            'total_paid': str(total_paid),
            'number_of_payments': payments.count(),
        },
        'clearance_status': 'CLEARED' if not library_data['has_fines'] else 'NOT CLEARED'
    }

    return Response(consolidated)