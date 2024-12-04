# Use this file for your templated views only
# views.py

from django.shortcuts import get_object_or_404
from django.http import JsonResponse
from django.views import generic
from django.urls import reverse_lazy, reverse
from django.contrib import messages
from .models import Albums, Songs, MusicManagerUser, AlbumTrackList
from django.utils.translation import gettext as _
from django.contrib.messages.views import SuccessMessageMixin
from django.http import HttpResponseForbidden
from django.contrib.auth import login, authenticate
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import render, redirect
from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import AlbumSerializer, SongSerializer, AlbumTrackListSerializer
from rest_framework.permissions import AllowAny
from .forms import UserRegistrationForm

class HomePageView(LoginRequiredMixin, generic.ListView):
    model = Albums
    template_name = 'home.html' # Specify your template name here
    context_object_name = 'albums'

    def get_queryset(self):
        if MusicManagerUser.permission == MusicManagerUser.ARTIST:
            return Albums.objects.filter(artist=MusicManagerUser.display_name)
        return Albums.objects.all()

class AlbumListView(LoginRequiredMixin, generic.ListView):
    model = Albums
    fields = '__all__'
    template_name = 'album_list.html' # Specify your template name here
    context_object_name = 'albums'

    def get_queryset(self):
        user_display_name = MusicManagerUser.display_name
        user_permission = MusicManagerUser.permission

        if user_permission == MusicManagerUser.ARTIST:
            return Albums.objects.filter(artist=user_display_name)
        else:
            return Albums.objects.all()


class AlbumDetailView(LoginRequiredMixin, generic.DetailView):
    model = Albums
    fields = '__all__'
    template_name = 'album_detail.html' # Specify your template name here

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tracklist'] = [{
             'title': song.title,
             'length': song.length,
            } for song in self.object.tracks.all()]
        context['short_description'] = (self.object.description[:255] + '…') if self.object.description and len(self.object.description) > 255 else self.object.description
        context['release_year'] = self.object.release_date.year
        context['total_playtime'] = sum(song.length for song in self.object.tracks.all())
        return context

class AlbumCreateView(LoginRequiredMixin, SuccessMessageMixin, generic.edit.CreateView):
    model = Albums
    fields = '__all__' # Specify your fields here
    template_name = 'album_form.html' # Specify your template name here
    success_message = _('Album created successfully.')

    def form_valid(self, form):
        self.object = form.save()
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('')



class AlbumUpdateView(LoginRequiredMixin, SuccessMessageMixin, generic.edit.UpdateView):
    model = Albums
    fields = '__all__' # Specify your fields here
    template_name = 'album_update.html' # Specify your template name here
    success_message = _('Album updated successfully.')

    def dispatch(self, request, *args, **kwargs):
        #Fetch the album object
        self.object = self.get_object()
        user = request.user

        if user.is_superuser:
            return super().dispatch(request, *args, **kwargs)

        if not (request.user.groups.filter(name='editor').exists() or
                (request.user.groups.filter(name='artist').exists() and request.user.display_name == self.object.artist)):
            return HttpResponseForbidden('You are not allowed to edit this album')

        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form): # Save the object
        self.object = form.save()
        return super().form_valid(form)

    def get_success_url(self):
       return reverse_lazy('album_list')

class AlbumDeleteView(LoginRequiredMixin, generic.edit.DeleteView):
    model = Albums
    template_name = 'album_confirm_delete.html' # Specify your template name here
    success_message = ('Album deleted successfully.')

    def dispatch(self, request, *args, **kwargs):
        #Fetch the album object
        self.object = self.get_object()
        user = request.user
        # Allow access if the user is a superuser
        if user.is_superuser:
            return super().dispatch(request, *args, **kwargs)

        # Check if user is in editor group or artist group and is the artist of the album
        if not (user.groups.filter(name='editor').exists() or
                (user.groups.filter(name='artist').exists() and getattr(user, 'display_name', '') == self.object.artist)):
            return HttpResponseForbidden('You are not allowed to delete this album.')

        return super().dispatch(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['album'] = self.object
        return context

    def get_success_url(self):
        messages.success(self.request, _('Album deleted successfully.'))
        return reverse_lazy('album_list') # Specify your URL name here

class CustomLoginView(LoginView):
    template_name = 'registration/login.html'

    def form_invalid(self, form):
        messages.error(self.request, 'Invalid username or password.')
        return super().form_invalid(form)

    def get_success_url(self):
        user = self.request.user
        if user.permission == MusicManagerUser.ARTIST:
            return reverse_lazy('album_list')
        else:
            return reverse_lazy('home')

class CustomLogoutView(LogoutView):
    template_name = 'logout.html'
    next_page = reverse_lazy('login')

    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)

class AlbumListCreateAPIView(generics.ListCreateAPIView):
    queryset = Albums.objects.all()
    serializer_class = AlbumSerializer
    permission_classes = [AllowAny]

    def perform_create(self, serializer):
        serializer.save()

class AlbumDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Albums.objects.all()
    serializer_class = AlbumSerializer
    permission_classes = [AllowAny]

class SongListCreateAPIView(generics.ListCreateAPIView):
    queryset = Songs.objects.all()
    serializer_class = SongSerializer

class SongDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Songs.objects.all()
    serializer_class = SongSerializer

class AlbumTrackListView(generics.ListCreateAPIView):
    queryset = AlbumTrackList.objects.all()
    serializer_class = AlbumTrackListSerializer

class AlbumTrackDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = AlbumTrackList.objects.all()
    serializer_class = AlbumTrackListSerializer

class RegisterView(generic.CreateView):
    model = MusicManagerUser
    form_class = UserRegistrationForm
    template_name = 'registration/register.html'
    success_url = reverse_lazy('login')

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return redirect(self.success_url)

    def get(self, request):
         form = UserRegistrationForm()
         return render(request, 'registration/register.html', {'form': form})

    def post(self, request):
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home') # Redirect to a desired page after registration
        return render(request, 'registration/register.html', {'form': form})


class ListApiEndpoints(APIView):
    permission_classes = [AllowAny]

    def get(self, request, *args, **kwargs):
        data = {
            'albums': {
                'list_create': reverse_lazy('album-list-create-api'),
                'detail': reverse_lazy('album-detail-api', kwargs={'pk': 1}).replace('/1/', '/<int:pk>/')
            },
            'songs': {
                'list_create': reverse_lazy('song-list-create-api'),
                'detail': reverse_lazy('song-detail-api', kwargs={'pk': 1}).replace('/1/', '/<int:pk>/')
            },
            'tracklist': {
                'list_create': reverse_lazy('tracklist-list-create-api'),
                'detail': reverse_lazy('tracklist-detail-api', kwargs={'pk': 1}).replace('/1/', '/<int:pk>/')
            }
        }
        return Response(data)