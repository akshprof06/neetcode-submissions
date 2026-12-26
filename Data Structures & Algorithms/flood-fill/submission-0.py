class Solution:
    def dfs(self,image,sr,sc,original,color):
        ROWS,COLS = len(image),len(image[0])
        
        if not (0 <= sr <ROWS and 0 <= sc < COLS):
            return
        if image[sr][sc] != original:
            return 
        image[sr][sc] = color

        self.dfs(image,sr+1,sc,original,color)
        self.dfs(image,sr-1,sc,original,color)
        self.dfs(image,sr,sc+1,original,color)
        self.dfs(image,sr,sc-1,original,color)

    
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        original = image[sr][sc]
        if original == color:
            return image
        self.dfs(image,sr,sc,original,color)
        return image
        
