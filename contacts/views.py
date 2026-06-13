from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.contrib import messages
from .models import Contact
from .forms import ContactForm

def contact_list(request):
    query = request.GET.get('q', '')
    category_filter = request.GET.get('category', '')
    
    contacts = Contact.objects.all()
    
    if query:
        contacts = contacts.filter(
            Q(first_name__icontains=query) |
            Q(last_name__icontains=query) |
            Q(email__icontains=query) |
            Q(phone__icontains=query) |
            Q(company__icontains=query) |
            Q(job_title__icontains=query)
        )
        
    if category_filter:
        contacts = contacts.filter(category=category_filter)
        
    # Get active/selected contact for split view
    active_contact_id = request.GET.get('active', '')
    active_contact = None
    if active_contact_id:
        try:
            active_contact = Contact.objects.get(id=active_contact_id)
        except Contact.DoesNotExist:
            pass
            
    if not active_contact and contacts.exists():
        active_contact = contacts.first()

    categories = Contact.Category.choices
    
    context = {
        'contacts': contacts,
        'active_contact': active_contact,
        'categories': categories,
        'query': query,
        'selected_category': category_filter,
    }
    return render(request, 'contacts/contact_list.html', context)

def contact_create(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save()
            messages.success(request, f"Le contact {contact} a été créé avec succès.")
            return redirect(f"/?active={contact.id}")
    else:
        form = ContactForm()
        
    return render(request, 'contacts/contact_form.html', {
        'form': form,
        'title': "Ajouter un contact"
    })

def contact_update(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    if request.method == 'POST':
        form = ContactForm(request.POST, instance=contact)
        if form.is_valid():
            contact = form.save()
            messages.success(request, f"Le contact {contact} a été modifié avec succès.")
            return redirect(f"/?active={contact.id}")
    else:
        form = ContactForm(instance=contact)
        
    return render(request, 'contacts/contact_form.html', {
        'form': form,
        'contact': contact,
        'title': "Modifier le contact"
    })

def contact_delete(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    if request.method == 'POST':
        name = str(contact)
        contact.delete()
        messages.success(request, f"Le contact {name} a été supprimé.")
        return redirect('/')
    return render(request, 'contacts/contact_confirm_delete.html', {
        'contact': contact
    })
