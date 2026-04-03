from django.shortcuts import render, redirect, get_object_or_404
from .models import Player
from .forms import PlayerForm

# READ
def player_list(request):
    players = Player.objects.all()
    return render(request, 'players/player_list.html', {'players': players})

# CREATE
def player_create(request):
    form = PlayerForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('player_list')
    return render(request, 'players/player_form.html', {'form': form})

# UPDATE
def player_update(request, id):
    player = get_object_or_404(Player, id=id)
    form = PlayerForm(request.POST or None, instance=player)
    if form.is_valid():
        form.save()
        return redirect('player_list')
    return render(request, 'players/player_form.html', {'form': form})

# DELETE
def player_delete(request, id):
    player = get_object_or_404(Player, id=id)
    player.delete()
    return redirect('player_list')