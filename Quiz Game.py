class Quiz:

    def __init__(self,arr):
        self.arr = arr

    def Space(self):
        while True:
            print("\nQ1.Which planet is known as the \"Red Planet\"?")
            print("A. Venus\nB. Mars\nC. Jupiter\nD. Saturn")

            answer = str(input("\nEnter your answer: ").upper().strip())

            if answer in ['MARS','B','2']:
                print("Your answer is Correct!!!!")
                self.arr.append(1)
                print(line)
                break

            elif answer in ['VENUS','JUPITER','SATURN','A','C','D','1','3','4']:
                print("Your answer is Wrong!!!!")
                print(line)
                break

            else:
                print("Invalid Input Please Try Again!!!!")
                print(line)

        while True:
            print('\nQ2.What is the name of our galaxy?')
            print("A. Andromeda\nB. Whirlpool\nC. Sombrero\nD. Milky Way")

            answer = str(input("\nEnter your answer: ").upper().strip())

            if answer in ['MILKY WAY','D','4']:
                print('Your answer is Correct!!!!')
                self.arr.append(1)
                print(line)
                break

            elif answer in ['ANDROMEDA','WHIRLPOOL','SOMBRERO','A','B','C','1','2','3']:
                print("Your answer is Wrong!!!!!")
                print(line)
                break

            else:
                print("Invalid Input Please Try Again!!!!")
                print(line)

        while True:
            print("Q3.What is the Sun primarily made of?")
            print('A. Oxygen\nB. Hydrogen\nC. Iron\nD. Carbon')

            answer = str(input("\nEnter your answer: ").upper().strip())

            if answer in ['HYDROGEN','B','2']:
                print('Your answer is Correct!!!!')
                self.arr.append(1)
                print(line)
                break

            elif answer in ['OXYGEN','IRON','CARBON','A','C','D','1','3','4']:
                print("Your answer is Wrong!!!!!")
                print(line)
                break

            else:
                print("Invalid Input Please Try Again!!!!")
                print(line)

        self.Final_Score()

    def General_Science(self):
        while True:
            print("\nQ1.Which gas is most abundant in Earth\'s atmosphere?")
            print("A. Oxygen\nB. Nitrogen\nC. Carbon dioxide\nD. Hydrogen")

            answer = str(input("\nEnter your answer: ").upper().strip())

            if answer in ['NITROGEN','B','2']:
                print('Your answer is Correct!!!!')
                self.arr.append(1)
                print(line)
                break

            elif answer in ['OXYGEN','CARBON DIOXIDE','HYDROGEN','A','C','D','1','3','4']:
                print("Your answer is Wrong!!!!!")
                print(line)
                break

            else:
                print("Invalid Input Please Try Again!!!!")
                print(line)

        while True:
            print("\nQ2.What is the SI unit of force?")
            print('A. Joule\nB. Watt\nC. Newton\nD. Pascal')

            answer = str(input("\nEnter your answer: ").upper().strip())

            if answer in ['NEWTON','C','3']:
                print('Your answer is Correct!!!!')
                self.arr.append(1)
                print(line)
                break

            elif answer in ['JOULE','WATT','PASCAL','A','B','D','1','2','4']:
                print("Your answer is Wrong!!!!!")
                print(line)
                break

            else:
                print("Invalid Input Please Try Again!!!!")
                print(line)

        while True:
            print('\nQ3.Which organ is responsible for filtering blood in the human body?')
            print("A. Heart\nB. Lungs\nC. Kidneys\nD. Liver")

            answer = str(input("\nEnter your answer: ").upper().strip())

            if answer in ['KIDNEYS','3','C']:
                print('Your answer is Correct!!!!')
                self.arr.append(1)
                print(line)
                break

            elif answer in ['A','B','D','1','2','4','HEART','LUNGS','LIVER']:
                print("Your answer is Wrong!!!!!")
                print(line)
                break

            else:
                print("Invalid Input Please Try Again!!!!")
                print(line)

        self.Final_Score()

    def Geography(self):
        while True:
            print('\nQ1.Which is the largest continent in the world?')
            print("A. Africa\nB. Asia\nC. Europe\nD. North America")

            answer = str(input("\nEnter your answer: ").upper().strip())

            if answer in ['ASIA','2','B']:
                print('Your answer is Correct!!!!')
                self.arr.append(1)
                print(line)
                break

            elif answer in ['AFRICA','EUROPE','NORTH AMERICA','A','C','D','1','3','4']:
                print("Your answer is Wrong!!!!!")
                print(line)
                break

            else:
                print("Invalid Input Please Try Again!!!!")
                print(line)

        while True:
            print('\nQ2.Which river is the longest in the world?')
            print('A. Amazon River\nB. Nile River\nC. Yangtze River\nD. Mississippi River')

            answer = str(input("\nEnter your answer: ").upper().strip())

            if answer in ['NILE RIVER','2','B']:
                print('Your answer is Correct!!!!')
                self.arr.append(1)
                print(line)
                break

            elif answer in ['AMAZON RIVER','YANGTZE RIVER','MISSISSIPPI RIVER','A','C','D','1','3','4']:
                print("Your answer is Wrong!!!!!")
                print(line)
                break

            else:
                print("Invalid Input Please Try Again!!!!")
                print(line)

        while True:
            print('\nQ3.Mount Everest is located in which mountain range?')
            print('A. Alps\nB. Andes\nC. Himalayas\nD. Rockies')

            answer = str(input("\nEnter your answer: ").upper().strip())

            if answer in ['HIMALAYAS','3','C']:
                print('Your answer is Correct!!!!')
                self.arr.append(1)
                print(line)
                break

            elif answer in ['A','B','D','1','2','4','ALPS','ANDES','ROCKIES']:
                print("Your answer is Wrong!!!!!")
                print(line)
                break

            else:
                print("Invalid Input Please Try Again!!!!")
                print(line)

        self.Final_Score()

    def Final_Score(self):

        if len(self.arr) == 3:
            print("\nYour Final Score: 3/3")
            print(line)

        elif len(self.arr) == 2:
            print("\nYour Final Score: 2/3")
            print(line)

        elif len(self.arr) == 1:
            print("\nYour Final score: 1/3")
            print(line)

        else:
            print("\nYour Final Score: 0/3")
            print(line)

def Main():
    while True:
        try:
            arr = []
            print('\n-----------Categories-----------')
            print('1.Space')
            print('2.General Science')
            print('3.Geography')
            print('4.Exit')

            categories = int(input('Enter Category of Quiz: '))

            Quiz_Game = Quiz(arr)

            if categories == 1:
                print('\n..........................Enjoy your game..........................')
                Quiz_Game.Space()

            elif categories == 2:
                print('\n..........................Enjoy your game..........................')
                Quiz_Game.General_Science()

            elif categories == 3:
                print('\n..........................Enjoy your game..........................')
                Quiz_Game.Geography()

            elif categories == 4:
                print("\n<----------------------------------------------THANK YOU FOR PLAYING WITH US---------------------------------------------->")
                print('<----------------------------------------------PLAESE COME AGAIN TO PLAY WITH US---------------------------------------------->')
                break

            else:
                print('\nInvalid Input Please Try Again!!!!!')

        except ValueError:
            print("\nPlease Enter the Integer Value!!!!!!")

line = '-' * 100
print('<----------------------------------------------Welcome To Quiz Game---------------------------------------------->')
print('\nNOTE:\nThis Quiz Game contains 3 Categories choose Wisely')
print('Your Final Score will Be visible on screen after the completion of the quiz.')
print('Now Choose Your Category of Quiz.')
Main()