import csv
class LoadDatasetModule:
    def __init__(self, file_path):
        self.file_path = file_path
        self.artist_song = {}
    """massage the csv, convert it to dictionary for easy use"""
    def load_dataset(self):
        try:
            with open(self.file_path, "r", encoding="utf-8") as data_file:
                file_reader = csv.DictReader(data_file)
  
                for row in file_reader:
                    artist_name = row["artists"].strip()
                    track_name = row["name"].strip()
                    track_id = row.get("id", "").strip()
                    other_fields = {
                        "track_id": track_id,
                        "valence": float(row["valence"]),
                        "year": int(row["year"]),
                        "acousticness": float(row["acousticness"]),
                        "danceability": float(row["danceability"]),
                        "energy": float(row["energy"]),
                        "loudness": float(row["loudness"]),
                        "speechiness": float(row["speechiness"]),
                        "instrumentalness": float(row["instrumentalness"]),
                        "liveness": float(row["liveness"]),
                        "tempo": float(row["tempo"]),
                        "popularity": int(row.get("popularity", 0))
                    }
                    if artist_name not in self.artist_song:
                        self.artist_song[artist_name] = {}
                    self.artist_song[artist_name][track_name] = other_fields
        except FileNotFoundError:
            print("No Dataset file found")
            raise FileNotFoundError("No Dataset file found")
        except Exception as e:
            print("Error loading dataset: ", e)
            raise Exception("Error loading dataset: ", e)
        except KeyError as e:
            print("An expected column is missing: ", e)
            raise KeyError("An expected column is missing: ", e)
        except ValueError:
            print("Numeric value in dataset is invalid")
            raise ValueError("Numeric value in dataset is invalid")
        # Return the artist song
        return self.artist_song
    
    def get_artist_names(self):
        return sorted(list(self.artist_song.keys()))
    def get_track_names(self):
        tracks=[]
        for artist_tracks in self.artist_song.values():
            tracks.extend(artist_tracks.keys())
        return sorted(list(set(tracks)))
    def get_tracks_for_artist(self, artist_name):
        if artist_name in self.artist_song:
            return sorted(list(self.artist_song[artist_name].keys()))
        return []
    def get_artist_tracks(self, artist_name):
        return self.artist_song.get(artist_name, {})