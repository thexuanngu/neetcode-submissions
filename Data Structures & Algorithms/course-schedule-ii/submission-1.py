class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        need = [0] * numCourses
        dependencies = defaultdict(list)

        for c, prereq in prerequisites:
            dependencies[prereq].append(c)
            need[c] += 1

        res = []
        ready = [c for c in range(numCourses) if need[c] == 0]

        while ready:
            c = ready.pop()
            res.append(c)
            for d in dependencies[c]:
                need[d] -= 1
                if need[d] == 0:
                    ready.append(d)

        return res if len(res) == numCourses else []