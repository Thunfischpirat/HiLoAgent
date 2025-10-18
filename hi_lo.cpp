#include <iostream>
#include <random>
#include <chrono>
#include <limits>

void ignoreLine()
{
   std::cin.ignore(std::numeric_limits<std::streamsize>::max(), '\n');
}

bool hasUnextractedInput()
{
   return !std::cin.eof() && std::cin.peek() != '\n';
}

int getUserGuess() {
   int userGuess{};
   while (true) {
      std::cout << "Guess a number: " << std::endl;
      std::cin >> userGuess;
      
      if (!std::cin || hasUnextractedInput())
      {
         if (std::cin.eof())
            std::exit(0);
         std::cin.clear();
         ignoreLine();
         continue;
      } 

      if (userGuess > 100 || userGuess < 1) {
         std::cout << "Guess must be between 1 and 100." << std::endl;
         continue;
      }

      return userGuess;
   }
}

bool checkPlayAgain() 
{
   char userInput{};
   while (true) 
   {
      std::cout << "Do you want to play again ?" << std::endl;
      std::cin >> userInput;

      if (!std::cin || hasUnextractedInput())
      {
         if (std::cin.eof())
            std::exit(0);
         std::cin.clear();
         ignoreLine();
         continue;
      } 

      if (userInput == 'n')
	    return false;
      else if (userInput == 'y')
	    return true;
      else {
         std::cout << "Please enter y or n." << std::endl;
         continue;
      }
   }
}

int main()
{
   std::mt19937 mt{static_cast<std::mt19937::result_type>
                   (std::chrono::steady_clock::now().time_since_epoch().count())
                   };
   std::uniform_int_distribution nums{ 1, 100 };
 
   bool won { false };

   do {

      const int guessNum { nums(mt) };

      int userGuess{};
      
      for (int i{ 1 }; i <= 7; i++) {
	 userGuess = getUserGuess();     
	 if (userGuess == guessNum) {
            won = true;
            break;
	 }
	 else if (userGuess > guessNum) 
	    std::cout << "You guessed too high." << std::endl;
	 else
	    std::cout << "You guessed too low." << std::endl;
	 
	 std::cout << "You have " << 7 - i << " guesses left" << std::endl;
      }

      if (won) 
         std::cout << "You guessed correctly!" << std::endl;
      else 
         std::cout << "You lost, the correct number is: " << guessNum << std::endl;

   } while (checkPlayAgain()); 
      
   return 0;
}
