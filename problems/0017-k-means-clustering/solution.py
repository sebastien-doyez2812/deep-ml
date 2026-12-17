import numpy as np

def distance_eucli(A, B):
    return np.sqrt((A[0] - B[0])**2 + (A[1] - B[1])**2)



def k_means_clustering(points: list[tuple[float, ...]], k: int, initial_centroids: list[tuple[float, ...]], max_iterations: int) -> list[tuple[float, ...]]:
    centroids = initial_centroids
    for n in range(max_iterations):
        dists = []
        for curr_pt in points:
            closest_point = centroids[0]
            closest_distance = distance_eucli(curr_pt, centroids[0])

            for i in range(1, k):
                distance =  distance_eucli(curr_pt, centroids[i])
                if closest_distance > distance:
                    closest_point = centroids[i]
                    closest_distance = distance
            dists.append((curr_pt,closest_point, closest_distance))
        
        new_centroid = []
        
        for curr_centroid in centroids:
            nb = 0
            sum_elemnt = [0.0 for i in range(len(centroids[0]))]
        
            for elements in dists:
                if elements[1] == curr_centroid:
                    pt = elements[0]
                    nb += 1
                    for i in range(len(centroids[0])):
                        sum_elemnt[i] += pt[i]
                        
            if nb > 0:
                new_centroid.append(tuple(sum_elemnt[idx] / nb for idx in range(len(centroids[0]))))
            else:
                new_centroid.append(curr_centroid)
    return new_centroid

# def k_means_clustering(points: list[tuple[float, ...]], k: int, initial_centroids: list[tuple[float, ...]], max_iterations: int) -> list[tuple[float, ...]]:
#     centroids = initial_centroids
#     for n in range(max_iterations):
#         dists = []
#         for curr_pt in points:
#             closest_point = centroids[0]
#             closest_distance = distance_eucli(curr_pt, centroids[0])

#             for i in range(1, k):
#                 distance =  distance_eucli(curr_pt, centroids[i])
#                 if closest_distance > distance:
#                     closest_point = centroids[i]
#                     closest_distance = distance
#             dists.append((curr_pt,closest_point, closest_distance))

#         new_centroid = []
#         for curr_centroid in centroids:
#             nb = 0
#             sum_x = 0.0
#             sum_y = 0.0

#             for elements in dists:
#                 if elements[1] == curr_centroid:
#                     pt = elements[0]
#                     nb += 1
#                     sum_x += pt[0]
#                     sum_y += pt[1]

#             if nb > 0:
#                 new_centroid.append((sum_x / nb, sum_y / nb))
#             else:
#                 new_centroid.append(curr_centroid)
#     return new_centroid