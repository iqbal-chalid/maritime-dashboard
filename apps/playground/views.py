from django.shortcuts import render


def glb_viewer(request):
    return render(request, "playground/glb_viewer.html")
