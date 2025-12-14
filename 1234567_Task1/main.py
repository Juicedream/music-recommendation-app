from user_interface_module import UserInterfaceGUI
from load_dataset_module import LoadDatasetModule
from similarity_module import SimilarityModule
import traceback

def main():
        data_loader = LoadDatasetModule("data.csv")
        artist_song = data_loader.load_dataset()
        
     
        similarity_module = SimilarityModule(artist_song)
        
        music_app = UserInterfaceGUI(artist_song, similarity_module, data_loader)
        music_app.run()
        


if __name__ == "__main__":
    main()


