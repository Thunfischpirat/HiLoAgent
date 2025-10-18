# HiLoAgent

Very simple agent written in Python to play an implementation of the hi-lo game from chaper 8 of learncpp.com.

## Usage
To test the agent compile the C++ programm and execute the Python script.

```console
g++ hi_lo.cpp -o hi_lo
python play_hi_lo.py
```

## Future Work
- Test the agent on many game iterations and create statistics about its performance.
- Add mathematical proof for how many guesses the agent needs to make to be guaranteed to win the game.
- Expand this proof to non-uniform distributions.
- Use reinforcement learning to make the agent learn optimal strategies on his own. 
