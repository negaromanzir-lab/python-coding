#modifying the global variable

enemies = 1

def increase_enemies():
    global enemies #this tells python that we want to use the global variable 'enemies' instead of creating a new local variable with the same name
    enemies += 1
    print(f"enemies inside function: {enemies}")

def increase_for_the_second():
    global enemies
    enemies += 2
    print(f"enemies that is inside the second functions {enemies}")

increase_enemies()
increase_for_the_second()
print(f"enemies outside function: {enemies}")
print(f"increase the enemies for the second time! {enemies}")