class Solution:
    def findAllRecipes(self, recipes: List[str], ingredients: List[List[str]], supplies: List[str]) -> List[str]:
        can_cook = {s:True for s in supplies} # r -> T/F
        recipe_index = {r:i for i, r in enumerate(recipes)} # soup: 0

        def dfs(item):
            if item in can_cook:         #item is not in supply or found later
                return can_cook[item]
            if item not in recipe_index: #item is not in recipes
                return False
            can_cook[item] = False          #circular

            for ing in ingredients[recipe_index[item]]:
                if not dfs(ing):
                    return False
            
            can_cook[item] = True
            return True
            
        return [r for r in recipes if dfs(r)]
