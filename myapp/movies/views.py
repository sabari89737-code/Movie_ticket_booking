from rest_framework import generics
from rest_framework.permissions import AllowAny
from .models import Movie, Show
from .serializers import MovieSerializer, ShowSerializer

# -------- Movies List --------
class MovieListView(generics.ListAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    permission_classes = [AllowAny]   # 🔥 IMPORTANT


# -------- Shows by Movie --------
class ShowListView(generics.ListAPIView):
    serializer_class = ShowSerializer
    permission_classes = [AllowAny]   # 🔥 IMPORTANT

    def get_queryset(self):
        movie_id = self.kwargs["movie_id"]
        return Show.objects.filter(movie_id=movie_id)
