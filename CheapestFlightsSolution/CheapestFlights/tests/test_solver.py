import unittest
from flight_solver import Solution

class TestCheapestFlights(unittest.TestCase):
    def setUp(self):
        self.solver = Solution()

    def test_example_1(self):
        # n = 4, flights = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]], src = 0, dst = 3, k = 1
        n = 4
        flights = [[0,1,100],[1,2,100],[2,0,100],[1,3,600],[2,3,200]]
        src = 0
        dst = 3
        k = 1
        # Path: 0 -> 1 -> 3 is cost 700 (1 stop). 0 -> 1 -> 2 -> 3 cost 400 (2 stops, invalid).
        result = self.solver.findCheapestPrice(n, flights, src, dst, k)
        self.assertEqual(result, 700)

    def test_example_2(self):
        # n = 3, flights = [[0,1,100],[1,2,100],[0,2,500]], src = 0, dst = 2, k = 1
        n = 3
        flights = [[0,1,100],[1,2,100],[0,2,500]]
        src = 0
        dst = 2
        k = 1
        # Path: 0 -> 1 -> 2 cost 200 (1 stop). 0 -> 2 cost 500 (0 stops). Min is 200.
        result = self.solver.findCheapestPrice(n, flights, src, dst, k)
        self.assertEqual(result, 200)

    def test_example_3(self):
        # n = 3, flights = [[0,1,100],[1,2,100],[0,2,500]], src = 0, dst = 2, k = 0
        n = 3
        flights = [[0,1,100],[1,2,100],[0,2,500]]
        src = 0
        dst = 2
        k = 0
        # Path 0 -> 1 -> 2 is 1 stop (too many).
        # Path 0 -> 2 is 0 stops. Cost 500.
        result = self.solver.findCheapestPrice(n, flights, src, dst, k)
        self.assertEqual(result, 500)

    def test_no_path(self):
        n = 5
        flights = [[0,1,100]]
        src = 0
        dst = 4
        k = 2
        result = self.solver.findCheapestPrice(n, flights, src, dst, k)
        self.assertEqual(result, -1)

    def test_complex_graph(self):
        n = 5
        # 0->1(10), 1->2(10), 2->3(10), 3->4(10) -> Total 40, 3 stops
        # 0->4(100) -> Total 100, 0 stops
        flights = [[0,1,10],[1,2,10],[2,3,10],[3,4,10],[0,4,100]]
        src = 0
        dst = 4
        
        # k=0 -> 100
        self.assertEqual(self.solver.findCheapestPrice(n, flights, src, dst, 0), 100)
        # k=1 -> 100 (short path too long)
        self.assertEqual(self.solver.findCheapestPrice(n, flights, src, dst, 1), 100)
        # k=2 -> 100 (short path too long)
        self.assertEqual(self.solver.findCheapestPrice(n, flights, src, dst, 2), 100)
        # k=3 -> 40 (0->1->2->3->4 is 3 stops)
        self.assertEqual(self.solver.findCheapestPrice(n, flights, src, dst, 3), 40)

if __name__ == '__main__':
    unittest.main()
