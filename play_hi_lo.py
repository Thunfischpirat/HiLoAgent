"""Simple Agent that plays the hi-lo game implemented in chapter 8 of learncpp.com"""

import subprocess
from enum import Enum

class State(Enum):
   Start = 0
   GuessTooLow = 1
   GuessTooHigh = 2
   Won = 3
   Lost = 4

class HiLowAgent:
   """Agent class that interacts with the game."""

   def __init__(self, lowest: int, highest: int):
      """
      Args;
	 lowest: initial minimum guess
	 highest: initial maximum guess
      """
      self.lowest = lowest
      self.highest = highest
      self.state = State.Start
      self.guess = (lowest + highest) // 2
      
   def parseProgramRes(self, res: str) -> None:
      """
      Parse the program response and adjust the agent state accordingly.
      
      Args: 
	 res: Programm response as string
      """
      print(res, end='')
      if "You guessed too low" in res:
         self.state = State.GuessTooLow
      elif "You guessed too high" in res:
         self.state = State.GuessTooHigh
      elif "You guessed correctly" in res:
         self.state = State.Won
      elif "You lost" in res:
         self.state = State.Lost 


   def checkFinished(self) -> bool:
      if self.state == State.Won:
         print("[Agent]: Agent won the game")
         return True
      elif self.state == State.Lost:
         print("[Agent]: Agent lost the game")
         return True
      else:
         return False
   
   def adaptGuess(self) -> None:
      """
      Adapt the minimum and maximum for any guess based on the programm feedback.
      """
      if self.state == State.GuessTooLow:
         self.lowest = self.guess
      elif self.state == State.GuessTooHigh:
         self.highest = self.guess

   def makeGuess(self) -> int:
      """
      Always guess the middle value between the minimum and maximum guess.
      """
      self.guess = (self.lowest + self.highest) // 2
      print(f"[Agent]: Guessing {self.guess}")
      return self.guess

if __name__ == "__main__":
   agent = HiLowAgent(1, 100)

   with subprocess.Popen(["./hi_lo"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) as proc:

      while not agent.checkFinished():
        agent.parseProgramRes(proc.stdout.readline())
        agent.adaptGuess()
        guess = agent.makeGuess()
        proc.stdin.write(f"{guess}\n")
        proc.stdin.flush()
        agent.parseProgramRes(proc.stdout.readline())
        agent.parseProgramRes(proc.stdout.readline())
      
      proc.terminate()
