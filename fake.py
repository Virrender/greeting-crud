from faker import Faker
fake= Faker()
from faker.providers import DynamicProvider

welcome_provider= DynamicProvider(
    provider_name="welcome",
    elements=["Hi", "Hello", "Hey", "Howdy", "Greetings", "Welcome", "Yo", "Sup", "Ahoy", "Aloha", "Bonjour", "Hola", "Ciao", "Namaste", "Salutations", "Goodday", "Morning", "Evening", "WelcomeBack", "Hiya", "Hullo", "G'day", "Wassup", "Peace", "Cheers", "Oi", "Friend", "Everyone", "Folks", "People"]
)

fake.add_provider(welcome_provider)

compliment_provider= DynamicProvider(
    provider_name="compliment",
    elements=["Awesome", "Amazing", "Excellent", "Fantastic", "Great", "Superb", "Outstanding", "Brilliant", "Wonderful", "Impressive", "Perfect", "Marvelous", "Splendid", "Exceptional", "Terrific", "Magnificent", "Incredible", "Fabulous", "Remarkable", "Stunning", "Spectacular", "Phenomenal", "Legendary", "Epic", "Beautiful", "Elegant", "Clever", "Smart", "Creative", "Talented", "Skilled", "Excellent", "Nice", "Cool", "Lovely", "Charming", "Radiant", "Strong", "Fearless", "Inspiring", "Admirable", "Remarkable", "Genius", "Ace", "Champion", "Winner", "Masterpiece", "Respect", "Bravo", "Kudos"]
)

fake.add_provider(compliment_provider)
