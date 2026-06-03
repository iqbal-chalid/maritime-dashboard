from django.shortcuts import render


def glb_viewer(request):
    return render(request, "playground/glb_viewer.html")


def glb_icon_viewer(request):
    return render(request, "playground/glb_icon_viewer.html")
