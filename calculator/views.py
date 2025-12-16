from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from datetime import datetime


calculation_history = []

def calculator_view(request):
    result = None
    error = None
    if request.method == 'POST':
        try:
            num1 = float(request.POST.get('num1'))
            num2 = float(request.POST.get('num2'))
            operation = request.POST.get('operation')
            
            if operation == '+':
                result = num1 + num2
            elif operation == '-':
                result = num1 - num2
            elif operation == '*':
                result = num1 * num2
            elif operation == '/':
                if num2 == 0:
                    error = "Division by zero is not allowed"
                else:
                    result = num1 / num2
            elif operation == '**':
                result = num1 ** num2
            elif operation == 'sqrt':
                if num1 < 0:
                    error = "Square root of negative number is not allowed"
                else:
                    result = num1 ** 0.5
            else:
                error = "Invalid operation"
            
            if result is not None:                
                calculation_history.append({
                    'num1': num1,
                    'num2': num2 if operation != 'sqrt' else None,
                    'operation': operation,
                    'result': result,
                    'timestamp': datetime.now()
                })
                if len(calculation_history) > 10:
                    calculation_history.pop(0)
                    
        except ValueError:
            error = "Invalid input. Please enter valid numbers."
    
    return render(request, 'calculator/calculator.html', {
        'result': result,
        'error': error
    })

@csrf_exempt
def calculate(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            num1 = float(data['num1'])
            num2 = float(data['num2'])
            operation = data['operation']
            
            if operation == '+':
                result = num1 + num2
            elif operation == '-':
                result = num1 - num2
            elif operation == '*':
                result = num1 * num2
            elif operation == '/':
                if num2 == 0:
                    return JsonResponse({'error': 'Division by zero is not allowed'})
                result = num1 / num2
            elif operation == '**':
                result = num1 ** num2
            elif operation == 'sqrt':
                if num1 < 0:
                    return JsonResponse({'error': 'Square root of negative number is not allowed'})
                result = num1 ** 0.5
            else:
                return JsonResponse({'error': 'Invalid operation'})
            
            calculation_history.append({
                'num1': num1,
                'num2': num2 if operation != 'sqrt' else None,
                'operation': operation,
                'result': result,
                'timestamp': datetime.now()
            })
            if len(calculation_history) > 10:
                calculation_history.pop(0)
                
            return JsonResponse({'result': result})
        except (ValueError, KeyError):
            return JsonResponse({'error': 'Invalid input'})
    
    return JsonResponse({'error': 'Method not allowed'})

def history_view(request):
    if request.method == 'POST' and 'clear_history' in request.POST:
        calculation_history.clear()
        return redirect('history')
    
    return render(request, 'calculator/history.html', {
        'history': calculation_history[::-1]
    })
