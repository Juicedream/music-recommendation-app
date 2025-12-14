import math
from statistics_module import StatisticsModule
class SimilarityModule:
    """
    shows calculations between artists using different similiarity metrics  SimilarityModule
    """
    def __init__(self, artist_song):
        self.artist_song = artist_song
    @staticmethod
    def euclidean(first_artist, second_artist):
        euclidean_method = math.sqrt(sum((a - b) ** 2 for a, b in zip(first_artist, second_artist)))
        return 1 / (1 + euclidean_method)
    @staticmethod
    def cosine(first_artist, second_artist):
        dot_product = sum(a * b for a,b in zip(first_artist, second_artist))
        normal1 = math.sqrt(sum(a * a for a in first_artist))
        normal2 = math.sqrt(sum(b * b for b in second_artist))
        if normal1 == 0 or normal2 == 0:
            return 0
        cosine = dot_product / (normal1 * normal2)
        return cosine
    @staticmethod
    def manhattan(first_artist, second_artist):
        manhattan = sum(abs(a - b) for a, b in zip(first_artist, second_artist))
        return 1 / (1 + manhattan)
    @staticmethod
    def pearson(first_artist, second_artist):
        mean1 = sum(first_artist) / len(first_artist)
        mean2 = sum(second_artist) / len(second_artist)
        numerator = sum((a - mean1) * (b - mean2) for a,b in zip(first_artist, second_artist))
        denominator_value = math.sqrt(sum((a - mean1) ** 2 for a in first_artist) * sum((b - mean2) ** 2 for b in second_artist))
        pearson = numerator / denominator_value
        if denominator_value == 0:
            return 0
        return pearson
    
    def get_track_features(self, artist_name, track_name):
        if artist_name not in self.artist_song:
            raise ValueError(f"The artist '{artist_name} is not found'")
        if track_name not in self.artist_song[artist_name]:
            raise ValueError(f"The track '{track_name} 'is not found for artist '{artist_name}'")
        features = self.artist_song[artist_name][track_name]
        return [
            features["valence"], features["acousticness"], features["danceability"],
            features["energy"], features["loudness"], features["instrumentalness"], features["liveness"], features["tempo"]
        ]
        
    def get_artist_features(self, artist_name):
        if artist_name not in self.artist_song:
            raise ValueError(f"The artist '{artist_name} is not found'")
        tracks = self.artist_song[artist_name]
        if not tracks:
            raise ValueError(f"No tracks found for this artist '{artist_name}'")
        features_available = ["valence", "acousticness", "danceability", "energy", "loudness", "speechiness", "instrumentalness", "liveness", "tempo"]
        average_features = []
        for feature in features_available:
            values = [track[feature] for track in tracks.values()]
            average_features.append(StatisticsModule.mean(values))
            
        return average_features
    
    def compare_tracks(self, first_artist, track1, second_artist, track2, metric_value="cosine"):
        vector1 = self.get_track_features(first_artist, track1)
        vector2 = self.get_track_features(second_artist, track2)
        metric_methods = {
            "euclidean": SimilarityModule.euclidean,
            "cosine": SimilarityModule.cosine,
            "manhattan": SimilarityModule.manhattan,
            "pearson": SimilarityModule.pearson,
        }
        if metric_value not in metric_methods:
            raise ValueError("The similiarity metric is invalid")
        
        return metric_methods[metric_value](vector1, vector2)
    
    # compare artist method
    def compare_artists(self, first_artist, second_artist, metric_value="cosine"):
        first_artist_vec = self.get_artist_features(first_artist)
        second_artist_vec = self.get_artist_features(second_artist)
        metric_methods = {
            "euclidean": SimilarityModule.euclidean,
            "cosine": SimilarityModule.cosine,
            "manhattan": SimilarityModule.manhattan,
            "pearson": SimilarityModule.pearson,
        }
        if metric_value not in metric_methods:
            raise ValueError("The similiarity metric is invalid")
        
        return metric_methods[metric_value](first_artist_vec, second_artist_vec)
    
    def get_top_similar_artists(self, target_artist, metric_value="cosine",top_n=5):
        if target_artist not in self.artist_song:
            raise ValueError(f"The artist '{target_artist}' is not found")
        similarities = {}
        for artist in self.artist_song.keys():
            if artist != target_artist:
                try:
                    similarity = self.compare_artists(target_artist, artist, metric_value)
                    similarities[artist] = similarity
                except Exception:
                    continue
                
        sorted_artists = sorted(similarities.items(), key=lambda x: x[1], reverse=True)
        return sorted_artists[:top_n]
    
    def get_top_similar_tracks(self, artist_name, track_name, metric_value="cosine",top_n=5):
        similarities = {}
        for artist in self.artist_song.keys():
            for track in self.artist_song[artist].keys():
                if artist == artist_name and track == track_name :
                    continue
                try:
                    similarity = self.compare_tracks(artist_name, track_name, artist, track, metric_value)
                    similarities[(artist, track)] = similarity
                except Exception:
                    continue
                
        sorted_tracks = sorted(similarities.items(), key=lambda x: x[1], reverse=True)
        return sorted_tracks[:top_n]
    
    def recommend_artists(self, target_artist, metric_value="cosine", num_recommendations=5):
        return self.get_top_similar_artists(target_artist, metric_value, num_recommendations)
    
    def recommend_tracks(self, artist_name, track_name, metric_value="cosine", num_recommendations=5):
        return self.get_top_similar_tracks(artist_name, track_name, metric_value, num_recommendations)