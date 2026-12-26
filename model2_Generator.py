import random
#gameplay generator model 2


"""
-----------------------------------------Pattern and Validation--------------------------------------------------------
"""
#pattern registry
PATTERNS = {}

#registering patterns decorator
def register_pattern(name, validator, difficulty):
    def decorator(func):
        PATTERNS[name] = {
            "builder": func,
            "validator": validator,
            "difficulty": difficulty
        }
        return func

    return decorator


#shared validators
def can_place_jump(length, height):
    if gameplay_Generator.slider + length > gameplay_Generator.level_length:
        return False
    elif gameplay_Generator.ground + height < 0:
        return False
    return True

def can_place_spike(length):
    if gameplay_Generator.slider + length > gameplay_Generator.level_length:
        return False
    return True


# specialized validators


"""
---------------------------------------Gameplay generator CLASS------------------------------------------------------
"""
class gameplay_Generator():
    def __init__(self, seconds):
        #don't need cube location var yet, for now always 1 above ground
        self.ground = 0
        self.on_ground = True
        self.time = seconds
        self.objects = []

        #slider for while loop
        self.slider = 0

        #calculations for level lengths
        self.coordinate_length = self.time * 276
        self.level_length = self.coordinate_length // 30




    """
    --------------------------------------generation Helper Functions----------------------------------------------
    """

    def block(self, x, y):
        self.objects.append({"ID": 1, "x": x, "y": y})
        print(f"Block placed at {x} , {y}")


    @register_pattern("four_gap_jump_up", can_place_jump(1, 4), None)
    def four_gap_jump_up(self, x, y):
        self.block(x + 4, y + 1)
        self.slider += 4
        self.ground += 1

    @register_pattern("four_gap_jump", can_place_jump(0,4), None)
    def four_gap_jump(self, x, y):
        self.block(x + 4, y)
        self.slider += 4

    @register_pattern("four_gap_jump_down", can_place_jump(-1,4), None)
    def four_gap_jump_down(self, x, y):
        self.block(x + 4, y - 1)
        self.slider += 4
        self.ground -= 1

    @register_pattern("three_gap_jump_up", can_place_jump(1,3), None)
    def three_gap_jump_up(self, x, y):
        self.block(x + 3, y + 1)
        self.slider += 3
        self.ground += 1

    @register_pattern("three_gap_jump", can_place_jump(0,3), None)
    def three_gap_jump(self, x, y):
        self.block(x + 3, y)
        self.slider += 3

    @register_pattern("three_gap_jump_down", can_place_jump(-1,3), None)
    def three_gap_jump_down(self, x, y):
        self.block(x + 3, y - 1)
        self.slider += 3
        self.ground -= 1

    def spike(self, x, y):
        self.objects.append({"ID": 8, "x": x, "y": y})
        print(f"Spike placed at {x} , {y}")     

    @register_pattern("double_spike", can_place_spike(4), None)
    def double_spike(self, x, y):
        self.spike(x + 1, y)
        self.spike(x + 2, y)
        self.block(x + 3, y - 1)
        self.block(x + 4, y - 1)
        self.slider += 4
        
    @register_pattern("triple_spike", can_place_spike(4), None)
    def triple_spike(self, x, y):
        self.spike(x + 1, y)
        self.spike(x + 2, y)
        self.spike(x + 3, y)
        self.block(x + 4, y - 1)
        self.slider += 4

    
    """
    ----------------------------------------Weighted Randomizer Generator-----------------------------------------
    """

    def get_valid_patterns(self):
        valid_patterns = []

        for name, pattern in PATTERNS.items():
            if pattern["validator"](self):
                valid_patterns.append(pattern)

        return valid_patterns

    """
    -----------------------------------------------Main gameplay-------------------------------------------------
    """

    def generate(self):
        """
        Current main gameplay generator

        - while loop starts at 0 for first block and ends at last editor spot
        - at each position, randomly choose what gameplay to insert (in this scenario, always on ground at implement)
        - or can do nothing
        """
        while self.slider < self.level_length:
            if self.slider <= 5:
                continue

            #1 is nothing, 2 is random gameplay insert
            choice = random.choice(1,2)
            if choice == 1:
                self.block(self.slider, self.ground)
                self.slider += 1
            else:
                gameplay_choices = self.get_valid_patterns
                chosen = random.choice(gameplay_choices)
                chosen["builder"](self, self.slider, self.ground)



#main
def main():
    pass


if __name__ == "__main__":
    main()