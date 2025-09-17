from django.http import HttpResponse
from django.shortcuts import render, reverse
from datetime import datetime
import os


def home_view(request):
    template_name = 'app/home.html'
    # впишите правильные адреса страниц, используя
    # функцию `reverse`
    pages = {
        'Главная страница': reverse('home'),
        'Показать текущее время': reverse('time'),
        'Показать содержимое рабочей директории': reverse('workdir')
    }
    
    # context и параметры render менять не нужно
    # подбробнее о них мы поговорим на следующих лекциях
    context = {
        'pages': pages
    }
    return render(request, template_name, context)


def time_view(request):
    # обратите внимание – здесь HTML шаблона нет, 
    # возвращается просто текст
    current_time = datetime.now()
    msg = f'Текущее время: {current_time.strftime("%d.%m.%Y %H:%M:%S")}'
    return HttpResponse(msg)


def workdir_view(request):
    def get_second_level_structure():
        """Функция для получения структуры второго уровня"""
        result = []
        
        try:
            # Первый уровень - корневая директория
            items = sorted(os.listdir())
            for item in items:
                full_path = os.path.join(os.getcwd(), item)
                
                if os.path.isfile(full_path):
                    size = os.path.getsize(full_path)
                    mod_time = datetime.fromtimestamp(os.path.getmtime(full_path))
                    result.append(f"📄 {item} ({size} bytes)")
                else:
                    result.append(f"📁 {item}/")
                    
                    # Второй уровень - содержимое подпапок
                    try:
                        sub_items = sorted(os.listdir(full_path))
                        for sub_item in sub_items:
                            sub_full_path = os.path.join(full_path, sub_item)
                            
                            if os.path.isfile(sub_full_path):
                                size = os.path.getsize(sub_full_path)
                                mod_time = datetime.fromtimestamp(os.path.getmtime(sub_full_path))
                                result.append(f"    📄 {sub_item} ({size} bytes)")
                            else:
                                result.append(f"    📁 {sub_item}/")
                                
                    except PermissionError:
                        result.append("Нет доступа к подпапке")
                    except Exception as e:
                        result.append(f"Ошибка: {str(e)}")
                        
        except Exception as e:
            result.append(f"Ошибка: {str(e)}")
            
        return result

    structure = get_second_level_structure()
    
    html_content = f'<h1>Структура рабочей директории</h1>'
    html_content += '<pre style="font-family: monospace; font-size: 14px; background: #f5f5f5; padding: 15px; border-radius: 5px;">'
    html_content += '\n'.join(structure)
    html_content += '</pre>'
    
    return HttpResponse(html_content)
    
