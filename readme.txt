CatBot – Final Project Documentation
Student: Lily Hoopes
Course: TCSS 498 Directed Readings: Independent Study in Programming – Python Discord Bot Development

Project Overview
For this independent study, I designed and built a custom Discord bot called CatBot using Python and the discord.py library. The goal was to learn the fundamentals of Python while building a real, functional software project that interacts with users in real time through Discord. CatBot has a cat-themed personality (=^._.^=) and was built and tested in a private Discord test server.

Summary of Implemented Features
Event Handling - CatBot responds to three core Discord events using asynchronous event handlers:

on_ready – Prints a confirmation message to the console when the bot connects successfully.
on_member_join – Automatically sends a welcome direct message to any new member who joins the server.
on_message – Listens to incoming messages and responds based on content, while ignoring its own messages to prevent loops.

Custom Commands (using the ! prefix)
!hello – CatBot greets the user by name with a mention.
!assign – Assigns the user to a role (e.g., "kitty cat") if it exists on the server.
!secret – A role-gated command; only users with the correct role can access it. Returns a permission error message if the role is missing.
!reply – CatBot replies directly to a specific message from the user.

Direct Messaging
CatBot can send private direct messages to users, used for the welcome message on member join as well as other interactions.
Role Assignment: Using discord.utils.get and add_roles, CatBot can look up existing server roles and assign them to users on command. Role-based access control is also implemented using @commands.has_role.
Polls via Reactions: CatBot can create poll-style messages (e.g., "New Poll – pick a cat") that users can respond to with emoji reactions.
Slash Commands: In addition to the prefix-based commands, slash commands were also implemented, making the bot more modern and user-friendly within Discord's interface.

Development Process
Weeks 1–2: Setup & Getting Connected
The first two weeks were spent setting up the development environment in Visual Studio Code, learning basic Python syntax, and connecting CatBot to Discord for the first time. I switched from C# to Python early on after researching how Discord bots are typically built, and because I had some prior Python experience. I used the discord.py library, set up a requirements.txt file for dependencies, created a Discord Developer account, configured the bot's profile (including cat-themed images and a banner), and added it to a private test server.

Weeks 3–4: Bringing CatBot Online
With the foundation in place, I wrote the core bot code: setting up intents, the command prefix, logging, and the first async event handlers. By the end of this phase, CatBot was live and online in the test server, able to respond to messages and events in real time.

Weeks 5–6: Custom Commands & Interactions
This phase focused on expanding CatBot's functionality with custom commands. I implemented role assignment, role-gated access, direct messaging, message replies, and polls. I used the YouTube tutorial as a starting point but added significantly custom features and behavior of my own — including CatBot's distinct cat personality across its responses.

Weeks 7–8: Testing, Slash Commands & Documentation
Final testing was done across all implemented features. Slash commands were added as an enhancement beyond the original proposal. This documentation was written to reflect everything completed throughout the project.

How you would run CatBot
CatBot is currently a local prototype and is not publicly shareable in its current state. The GitHub repository is kept private because the bot token, which authenticates CatBot with Discord's API, cannot be shared publicly without risking the bot being compromised. Each person running a Discord bot needs to create their own bot application through the Discord Developer Portal and generate their own token.

To run it locally on my own machine I do the following :

Open the project in Visual Studio Code.
Ensure a .env file exists in the root directory containing the private bot token:

   DISCORD_TOKEN=your_token_here

Install dependencies:

   pip install -r requirements.txt

Run the bot:

   python main.py

CatBot will come online in the Discord test server. Use ! prefix commands or slash commands to interact with it.

A future goal is to host the bot on a cloud service (such as Replit or Azure) so it runs continuously without needing to be started manually — but this is not yet implemented.

What I Did Not Implement
The original proposal included file I/O and data logging (saving command logs or user preferences to a JSON or text file). This feature was not completed within the project timeline. It remains a potential area for future development.

Reflection

What I Learned: 
This project gave me a strong practical foundation in Python. Going in, I had some basic Python experience, but working on a real project pushed me to actually apply concepts like asynchronous programming, event-driven design, and working with an external API. Using async/await and understanding how Discord's event system works was a big shift from writing simple scripts, everything had to be structured around events and responses happening in real time.
Working with the Discord API was also the most challenging part of the project. Knowing exactly which classes, methods, and intents Discord requires, and understanding how all the pieces connect, took real trial and error. There was a lot of reading documentation and testing small pieces of code to figure out what worked.

What I'm Most Proud Of:
What I enjoyed most about this project was how customizable it turned out to be. CatBot has its own personality, the cat-themed responses, the =^._.^= signature, the MEOW MEOW MEOW replies, and that was entirely by design. Building something with that level of creative control made the project feel genuinely mine. Knowing that I can keep adding to it and make it do practically anything I want is exciting.
I'm also proud of implementing slash commands, which went beyond the original project proposal and reflects real growth in understanding how the Discord API works.

Challenges:
The biggest challenge was learning the Discord API itself, understanding what permissions, intents, and code patterns Discord requires, and debugging issues that came from incorrect configurations rather than logic errors. Keeping the bot token secure (by using a .env file and making the repo private) was also an important early lesson.

Future Improvements
If I continue developing CatBot, I would like to:
Integrate AI: using a service like Amazon Bedrock to give CatBot conversational, AI-powered responses.
Implement data logging: saving user interactions or preferences to a JSON file, as originally proposed.
Host the bot continuously: deploying it on a cloud service like Replit or Azure so it stays online 24/7 without needing to run locally.
Expand slash commands: building out a fuller library of slash-command-based features.

Technical Resources Used
I used the following resources in the development of CatBot:
discord.py Documentation
YouTube Tutorial References
Discord Developer Portal
Visual Studio Code
Python (pip, dotenv, logging)


meow





