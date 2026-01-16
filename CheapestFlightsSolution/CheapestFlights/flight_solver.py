from typing import List
import collections
import heapq

class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        """
        Finds the cheapest price from src to dst with at most k stops.
        
        Args:
            n: Number of cities
            flights: List of [from, to, price]
            src: Source city
            dst: Destination city
            k: Max stops allowed
            
        Returns:
            The cheapest price or -1 if no route exists.
        """
        # # Adjacency list for graph
        # graph = collections.defaultdict(dict)
        # for s, d, w in flights:
        #     graph[s][d] = w

        # # Priority queue for Dijkstra's Algorithm
        # # (cost, stops, city)
        # pq = [(0, 0, src)]
        
        prices = [float('inf')] * n
        prices[src] = 0
        
        for _ in range(k + 1):
            temp_prices = list(prices)
            for s, d, p in flights:
                if prices[s] == float('inf'):
                    continue
                if prices[s] + p < temp_prices[d]:
                    temp_prices[d] = prices[s] + p
            prices = temp_prices
            
        return prices[dst] if prices[dst] != float('inf') else -1
