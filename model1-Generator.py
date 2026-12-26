"""
Geometry Dash Precedural Generator Coding project
-------------------------------------------------------------------------------------------------------------
Current documentation or wtv this is what I'm doing now:

- 10 seconds of gameplay
- difficulty NOT taken into account
- only basic blocks will be used
- Start using helper functions for structuring

-----------------------------------------------------------------------------------------------------------
"""
import random



class gameplay_generator():

    #ground will eventually need to change to account for start objects, for now always at 0 (base level)
    #the start_x is a slider that stops at each of the 92 squares in the gd editor's x direction for a 10 second
    #level and determines what to do with gameplay
    def __init__(self, time):
        self.ground = 0
        self.on_ground = True
        self.time = time
        self.coordinate_length = 0 #max x coords
        self.level_length = 0 #max editor spaces
        """
        will later use self.cube_location to determine position after pads / orbs
        """
        self.cube_location = 0 
        self.obj_dict = {}
        ###for self.objects: list of dictionaries
        self.objects = []
        self.start_jump = 0
        self.start_fall = 0


    def length(self):
        #this calculates the max x coords
        self.coordinate_length = self.time * 276
        #this calculates the max editor spaces (each editor space is 30 x / y coords)
        self.level_length = self.coordinate_length // 30

    """
    ---------------------------------------HELPER FUNCTION BELOW-------------------------------------------------
    """

    def choose_cube_action(self, i):
        jump = random.randint(1,4)

        if jump == 1 and self.level_length - i >= 4:
            #immediately make it known in a jump phase and indicate when jump started
            #must have enough space
            self.on_ground = False
            self.start_jump = i
            """"""
            print(f"jump at {i}, {self.ground + 1}")
            """"""
            #must also add a block immediately under player no matter what because player must jump from a block
            self.place_block(i, self.ground)
            """"""
            print(f"block placed at {i}, {self.ground}")
            """"""

            #determine whether the ground will rise or fall or neither
            #change ground, then have ending block placed
            if self.ground == 0:
                self.ground += random.choice([0, 1])
            else:
                self.ground += random.choice([-1, 0, 1])
            self.determine_landing(self.start_jump)

        #if not 1 but 2, initiate a quick, short fall sequence. Can only do this if not on ground
        elif jump == 2 and self.level_length - i >= 2 and self.ground >= 1:
            self.on_ground = False
            self.start_fall = i
            """"""
            print(f"falling at {i}, {self.ground + 1}")
            """"""
            #must also add a block immediately under player no matter what because player must fall from a block
            self.place_block(i, self.ground)
            """"""
            print(f"block placed at {i}, {self.ground}")
            """"""

            #ground will fall only by 1 block for now, place end block manually rather than using a function
            self.ground -= 1
            self.place_block(i + 2 ,self.ground)

        #if not 1, must be not a jump, still need to place a block
        else:
            self.place_block(i, self.ground)
            """"""
            print(f"block placed at {i}, {self.ground}")
            """"""
            return
        

    def place_block(self, x, y):
        self.objects.append({"ID": 1, "x": x, "y": y})

    def place_spike(self, x, y):
        self.objects.append({"ID": 8, "x": x, "y": y})
    
    def determine_landing(self, start):
        #place block at end
        self.place_block(start + 4 ,self.ground)
    
    def convert_dict(self):
        #converts dict of blocks to raw GD level string
        print()

    """
    --------------------------------Specific Gameplay Helper Functions-------------------------------------------
    """
    def single_spike(self, i):
        pass

    def double_spike(self, i):
        pass

    def triple_spike(self, i):
        pass

    def regular_jump(self, i):
        pass

    def two_tall_jump(self, i):
        pass    


    
    """
    ------------------------------------------MAIN Gameplay Generator---------------------------------------------
    """
    def generate(self):
        """
        Current main gameplay generator

        - ######################while loop starts at 0 for first block and ends at last editor spot
        - for each block where the cube is on the ground, program will decide whether to jump, fall, or simply move forwards.
                - cube will jump 1/4 times now
        - for each jump, program will decide whether to raise ground level and have cube land high,
            lower ground level to have land low, or keep ground level same (each 1/3 chance)
        
        -**no spikes are added on current layout
        """
        #change length
        self.length()
        for i in range(self.level_length):
            #base cases to give player time to react to spawning in (no blocks / spikes for first 4 blocks):
            if i < 5:
                continue

            elif i == self.level_length - 1:
                """"""
                print(f"level ended at horizontal block {i}")
                """"""

            else:
                #jump or no jump if on ground
                if self.on_ground:
                    self.choose_cube_action(i)
                    continue

                
                else:
                    """
                    -------------------------------------------------------------------------------------------
                    We are now in the jump phase or the falling phase
                    
                    - * ground can only be raised by 1, lowered by 1, or stay same for now
                    - use helper functions to create blocks 
                    - for now, always skip 4 or 2 blocks ahead to place ending block          
                    ------------------------------------------------------------------------------------------
                    """
                    if i == self.start_fall + 2:
                        #block already pre placed, simply reactivate on_ground
                        self.on_ground = True
                        """"""
                        print(f"landed from fall at {i}, {self.ground + 1}")
                        """"""
                        """"""
                        print(f"block placed at {i}, {self.ground}")
                        """"""
                    elif i == self.start_jump + 4:
                        #block already pre placed, simply need to reactivate on_ground
                        self.on_ground = True
                        """"""
                        print(f"landed from jump at {i}, {self.ground + 1}")
                        """"""
                        """"""
                        print(f"block placed at {i}, {self.ground}")
                        """"""
                    else:
                        """"""
                        print(f"airborne at horizontal {i}")
                        """"""
                        continue
                            
                



#main
def main():
    print("This is the main logic of the program.")
    #call function with small size first
    #5 seconds
    level = gameplay_generator(5)
    level.generate()


if __name__ == "__main__":
    main()