class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        numCoursesReq = [0] * numCourses
        dependencies = defaultdict(set)

        for c, prereq in prerequisites:
            dependencies[prereq].add(c)
            numCoursesReq[c] += 1

        taken = 0
        ready = [c for c, numC in enumerate(numCoursesReq) if numC == 0]

        while ready:
            c = ready.pop()
            taken += 1
            for d in dependencies[c]:
                numCoursesReq[d] -= 1
                if numCoursesReq[d] == 0:
                    ready.append(d)
        return taken == numCourses

        
