class Solution:
    def equalizeWater(self, buckets: List[int], loss: int) -> float:

        # Precision threshold for floating-point binary search.
        ERR = 1e-5

        # Fraction of water remaining after transferring.
        ratio = (100 - loss) / 100.0

        # Search space: possible target water levels.
        l, r = 0.0, float(max(buckets))

        # Check whether all buckets can reach water level x.
        def can(x: float) -> bool:
            extra = 0.0
            need = 0.0

            for b in buckets:

                # Current bucket has more water than target x.
                if b > x:

                    # Actual surplus after transfer loss.
                    extra += (b - x) * ratio

                else:

                    # Water required to reach target level x.
                    need += x - b

            # Check whether the available water covers the deficit.
            return extra >= need

        # Floating-point binary search for maximum feasible level.
        while r - l > ERR:

            # Candidate target water level.
            m = (l + r) / 2.0

            if can(m):

                # Feasible: keep m and try a higher water level.
                l = m

            else:

                # Not feasible: lower the target water level.
                r = m

        # Return the maximum feasible water level.
        return l