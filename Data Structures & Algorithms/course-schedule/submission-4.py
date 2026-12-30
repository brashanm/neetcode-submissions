class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        courses = {
            i: [] for i in range(numCourses)
        }

        visited = set()

        for course, prereq in prerequisites:
            courses[course].append(prereq)

        def dfs(c):
            if c in visited:
                return False

            if courses[c] == []:
                return True
            
            visited.add(c)
            for prereq in courses[c]:
                if not dfs(prereq):
                    return False
            
            visited.remove(c)
            courses[c] = []
            return True




        for c in range(numCourses):
            if not dfs(c):
                return False
        return True