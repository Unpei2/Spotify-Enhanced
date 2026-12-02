import random
import numpy as np
import os

from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parent

def fischer_yates_shuffle(songs):
    
    for i in range((len(songs)) - 1, 0  , -1):
        j = random.randint(0, i)
        temp = songs[i]
        songs[i] = songs[j]
        songs[j] = temp


def knn_search_one_vector(names, matrix, songName, playedSongs, k):

    # find the index of the song inside the matrix (which row)
    index = names.index(songName)

    # find the cosine similarity with all songs
    cosineSim = matrix @ matrix[index]

    # set own song to negative inf so that it doesnt get picked
    cosineSim[index] = -np.inf

    # loop goes to every played song and sets them to negative inf to not readd
    for j, name in enumerate(names):
        if name in playedSongs:
            cosineSim[j] = -np.inf

    # only count songs that arent infinite
    k = min(k, int(np.isfinite(cosineSim).sum()))

    topK = np.argsort(-cosineSim)[:k]
    
    return [(names[j], cosineSim[j]) for j in topK]

    # botK = np.argsort(cosineSim)[:k]
    # return [(names[j], cosineSim[j]) for j in botK]



def knn_search_min_vectors(prospect, k):
    # want to implement 3 vectors for one song later (maybe more accurate)
    pass

