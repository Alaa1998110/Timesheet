from django.shortcuts import render

from tasks.models import Tasks
from django.views import generic
from .forms import TasksForm



# def list_tasks(request):
#     list= Tasks.objects.all()
#     context = {'list': list}
#     return render(request, 'tasks/task_list.html', context)

class ListTasks(generic.ListView):
    model= Tasks
    template_name = 'tasks/task_list.html'
    context_object_name= 'lists'
    queryset = Tasks.objects.all().order_by('day')

# def add_tasks(request):
#     if request.method == 'POST':
#         day = request.POST.get('day')
#         task = request.POST.get('task')
#         Tasks.objects.create(day=day, task=task)
#     return render(request, 'tasks/task_add.html')

class Form(generic.FormView):
    form_class = TasksForm
    template_name = 'tasks/task_add.html'
    success_url = '/list_tasks/'
    
    def form_valid(self, form):
        form.save()
        return super().form_valid(form)

class AddTasks(generic.CreateView):
    model = Tasks
    template_name = 'tasks/task_add.html'
    fields = '__all__'
    success_url = '/list_tasks/'

# def delete_tasks(request):
#     if request.method == 'POST':
#       task_id = request.POST.get('task_id')
#       task = Tasks.objects.get(id=task_id)
#       task.delete()
#     return render(request,'tasks/task_delete.html')

class DeleteTasks(generic.DeleteView):
    model = Tasks
    template_name = 'tasks/task_delete.html'
    success_url = '/list_tasks/'
   
    # lookup_field = 'day'
    # lookup_url_kwarg = 'day'
    
class DetailTasks(generic.DetailView):
    model = Tasks
    template_name = 'tasks/task_detail.html'
    context_object_name = 'task'
    
class UpdateTasks(generic.UpdateView):
    model = Tasks
    template_name = 'tasks/task_update.html'
    fields = '__all__'
    success_url = '/list_tasks/'