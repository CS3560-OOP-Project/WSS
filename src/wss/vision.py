from .player import Direction

class Vision:
    """
    Looks at any tiles within range to determine the closest path to either food, water, gold, traders, etc.
    Different subclasses of Vision have different ranges
    """
    def __init__(self, player, map):
        self.player = player
        self.map = map

    def tilesInRange(self):
        return []

    def closestFood(self):
        currentX, currentY = self.player.position()
        closestCell = None
        closestDistance = None
        
        for dx, dy in self.tilesInRange():
            x = currentX + dx
            y = currentY + dy
        
            if self.map.in_bounds(x, y):
                cell = self.map.get_cell(x, y)
        
                if cell.bonuses.food > 0:
                    distance = max(abs(dx), abs(dy))
        
                    if closestCell is None or distance < closestDistance:
                        closestCell = x, y
                        closestDistance = distance

        if closestCell is None:
            return None
        
        targetX, targetY = closestCell
        return self.findPath(targetX, targetY)
                    

    def closestWater(self):
        currentX, currentY = self.player.position()
        closestCell = None
        closestDistance = None
        
        for dx, dy in self.tilesInRange():
            x = currentX + dx
            y = currentY + dy
        
            if self.map.in_bounds(x, y):
                cell = self.map.get_cell(x, y)
        
                if cell.bonuses.water > 0:
                    distance = max(abs(dx), abs(dy))
        
                    if closestCell is None or distance < closestDistance:
                        closestCell = x, y
                        closestDistance = distance

        if closestCell is None:
            return None
        
        targetX, targetY = closestCell
        return self.findPath(targetX, targetY)

    def closestGold(self):
        currentX, currentY = self.player.position()
        closestCell = None
        closestDistance = None
        
        for dx, dy in self.tilesInRange():
            x = currentX + dx
            y = currentY + dy
        
            if self.map.in_bounds(x, y):
                cell = self.map.get_cell(x, y)
        
                if cell.bonuses.gold > 0:
                    distance = max(abs(dx), abs(dy))
        
                    if closestCell is None or distance < closestDistance:
                        closestCell = x, y
                        closestDistance = distance

        if closestCell is None:
            return None
        
        targetX, targetY = closestCell
        return self.findPath(targetX, targetY)

    def closestTrader(self):
        currentX, currentY = self.player.position()
        closestCell = None
        closestDistance = None
        
        for dx, dy in self.tilesInRange():
            x = currentX + dx
            y = currentY + dy
        
            if self.map.in_bounds(x, y):
                cell = self.map.get_cell(x, y)
        
                if cell.trader is not None:
                    distance = max(abs(dx), abs(dy))
        
                    if closestCell is None or distance < closestDistance:
                        closestCell = x, y
                        closestDistance = distance

        if closestCell is None:
            return None
        
        targetX, targetY = closestCell
        return self.findPath(targetX, targetY)

    def easiestPath(self):
        currentX, currentY = self.player.position()
        cheapestCell = None
        lowestCost = None

        for dx, dy in self.tilesInRange():
            x = currentX + dx
            y = currentY + dy

            if self.map.in_bounds(x, y):
                cost = 0
                moveX = currentX
                moveY = currentY

                for move in self.findPath(x, y):
                    moveX = moveX + move.dx
                    moveY = moveY + move.dy
                    cost = cost + self.map.get_cell(moveX, moveY).terrain.movement

                if cheapestCell is None or cost < lowestCost:
                    cheapestCell = x, y
                    lowestCost = cost
                elif cost == lowestCost and x > cheapestCell[0]:
                    cheapestCell = x, y

        if cheapestCell is None:
            return None

        targetX, targetY = cheapestCell
        return self.findPath(targetX, targetY)

    def findPath(self, targetX, targetY):
        """
        Helper function used to convert a given coordinate into directions and instructions.
        Returns an list that contains a sequence of instructions that can be used to reach said coordinate/tile
        """
        currentX, currentY = self.player.position()
        instructions = []

        while currentX != targetX or currentY != targetY:

            if targetX > currentX and targetY < currentY:
                move = Direction.NE
            elif targetX > currentX and targetY == currentY:
                move = Direction.E
            elif targetX > currentX and targetY > currentY:
                move = Direction.SE
            elif targetX == currentX and targetY < currentY:
                move = Direction.N
            elif targetX == currentX and targetY > currentY:
                move = Direction.S
            elif targetX < currentX and targetY < currentY:
                move = Direction.NW
            elif targetX < currentX and targetY == currentY:
                move = Direction.W
            else:
                move = Direction.SW

            instructions.append(move)
            currentX = currentX + move.dx
            currentY = currentY + move.dy

            #TODO: Additionally calculate costs to move

        return instructions


class FocusedVision(Vision):
    def tilesInRange(self):
        return [(1, 1), (1, 0), (1, -1)]

class CautiousVision(Vision):
    def tilesInRange(self):
        return [(0, 1), (1, 0), (0, -1)]

class KeenEyedVision(Vision):
    def tilesInRange(self):
        return [(0, 1), (0, -1), (1, 1), (1, 0), (1, -1), (2, 0)]

class FarSightVision(Vision):
    def tilesInRange(self):
        return [(0, 2), (0, 1), (0, -1), (0, -2), (1, -2), (1, 1), (1, 2), (1, 0), (1, -1), (2, 1), (2, 0), (2, -1)]