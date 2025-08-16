"""
typing-speed-tester

"""

import time
import random
import os
import sys
from collections import defaultdict

# color codes for terminal
class Colors:
    RED='\033[91m'
    GREEN='\033[92m'
    YELLOW='\033[93m'
    BLUE='\033[94m'
    PURPLE='\033[95m'
    CYAN='\033[96m'
    WHITE='\033[97m'
    BOLD='\033[1m'
    UNDERLINE='\033[4m'
    END='\033[0m'

def clear_screen() :
    """clear the terminal screen"""
    os.system('cls' if os.name=='nt' else 'clear')

# printing reference taken from online
def print_header() :
    """print the application header"""
    print(f"{Colors.CYAN}{Colors.BOLD}")
    print("╔" + "═" * 58 + "╗")
    print("║║-" + " " * 18 + "TYPING SPEED TESTER" + " " * 19 +  "║")
    print("╚" + "═" * 58 + "╝")
    print(f"{Colors.END}")


# the sample text's are taken fron AI
def get_sample_texts() :
    """return sample texts for different difficulty levels"""
    return {
        'easy': [
            "The quick brown fox jumps over the lazy dog.",
            "A journey of a thousand miles begins with a single step.",
            "Life is what happens to you while you are busy making other plans.",
            "The only way to do great work is to love what you do.",
            "Be yourself everyone else is already taken."
        ],
        'medium': [
            "Programming is the art of telling another human being what one wants the computer to do.",
            "The best time to plant a tree was twenty years ago. The second best time is now.",
            "Success is not final, failure is not fatal: it is the courage to continue that counts.",
            "Innovation distinguishes between a leader and a follower in the modern world.",
            "The future belongs to those who believe in the beauty of their dreams and aspirations."
        ],
        'hard': [
            "Artificial intelligence, machine learning, and deep neural networks are revolutionizing technology.",
            "Cybersecurity professionals must constantly adapt to emerging threats and sophisticated attack vectors.",
            "Quantum computing represents a paradigm shift in computational capabilities and cryptographic security.",
            "Blockchain technology enables decentralized consensus mechanisms through cryptographic proof-of-work algorithms.",
            "Bioinformatics combines computational methods with biological data to advance personalized medicine research."
        ]
    }

def display_menu() :
    """display the main menu"""
    print(f"{Colors.YELLOW}{Colors.BOLD}Choose your options :{Colors.END}")
    print(f"{Colors.WHITE}1. {Colors.GREEN}Easy Level{Colors.WHITE} (Simple sentences)")
    print(f"2. {Colors.YELLOW}Medium Level{Colors.WHITE} (Moderate complexity)")
    print(f"3. {Colors.RED}Hard Level{Colors.WHITE} (Technical terms)")
    print(f"4. {Colors.PURPLE}Random Text{Colors.WHITE} (Mixed difficulty)")
    print(f"5. {Colors.CYAN}View Statistics{Colors.WHITE}")
    print(f"6. {Colors.BLUE}Instructions{Colors.WHITE}")
    print(f"7. {Colors.RED}Exit{Colors.WHITE}")
    print(f"{Colors.END}")

# bullet point is taken fron online
def display_instructions() :
    """display typing test instructions"""
    clear_screen()
    print_header()
    print(f"{Colors.CYAN}{Colors.BOLD}INSTRUCTIONS :{Colors.END}")
    print(f"{Colors.WHITE}• Type the displayed text as accurately and quickly as possible")
    print(f"• Press ENTER when you finish typing")
    print(f"• {Colors.GREEN}Green{Colors.WHITE} characters = correct")
    print(f"• {Colors.RED}Red{Colors.WHITE} characters = incorrect")
    print(f"• WPM = Words Per Minute (1 word = 5 characters)")
    print(f"• Accuracy = (Correct characters / Total characters) * 100")
    print(f"• Try to maintain both speed and accuracy{Colors.END}")
    input(f"\n{Colors.YELLOW}Press ENTER to return to menu...{Colors.END}")

def calculate_wpm(correct_chars,time_taken) :
    """calculate Words Per Minute (WPM)"""
    if time_taken==0:
        return 0
    words=correct_chars / 5  # standard : 1 word = 5 characters
    minutes=time_taken / 60
    return round(words / minutes , 2)

def calculate_accuracy(correct_chars,total_chars) : 
    """calculate typing accuracy percentage"""
    if total_chars==0 :
        return 0
    return round((correct_chars/total_chars) * 100 , 2)

def display_text_with_feedback(original_text,user_input) :
    """display the original text with color-coded feedback"""
    print(f"\n{Colors.BOLD}Original Text :{Colors.END}")
    print(f"{Colors.BLUE}{original_text}{Colors.END}")
    
    print(f"\n{Colors.BOLD}Your Input with Feedback :{Colors.END}")
    feedback_display=""
    
    for a, char in enumerate(original_text) :
        if a < len(user_input) :
            if user_input[a] == char :
                feedback_display += f"{Colors.GREEN}{char}{Colors.END}"
            else :
                feedback_display += f"{Colors.RED}{user_input[a]}{Colors.END}"
        else :
            feedback_display += f"{Colors.WHITE}{char}{Colors.END}"
    
    # show extra characters typed by user
    if len(user_input) > len(original_text):
        extra_chars = user_input[len(original_text):]
        feedback_display += f"{Colors.RED}{extra_chars}{Colors.END}"
    
    print(feedback_display)

def conduct_typing_test(text) :
    """conduct's the typing test and return results"""
    clear_screen()
    print_header()
    
    print(f"{Colors.BOLD}Type the following text :{Colors.END}")
    print(f"{Colors.BLUE}'{text}'{Colors.END}")
    print(f"\n{Colors.YELLOW}Press ENTER when ready to start........{Colors.END}")
    input()
    
    print(f"{Colors.GREEN}START TYPING NOW !!!!{Colors.END}")
    print(f"{Colors.BLUE}{text}{Colors.END}")
    print()
    
    start_time=time.time()
    user_input=input(f"{Colors.WHITE} > {Colors.END}")
    end_time=time.time()
    
    time_taken = end_time - start_time
    
    # calculate metrics
    correct_chars = sum(1 for a, char in enumerate(text) if a < len(user_input) and user_input[a] == char)
    total_chars = len(text)
    wpm = calculate_wpm(correct_chars , time_taken)
    accuracy = calculate_accuracy(correct_chars , total_chars)
    
    # display results
    clear_screen()
    print_header()
    display_text_with_feedback(text,user_input)
    
    print(f"\n{Colors.BOLD}RESULTS :{Colors.END}")
    print(f"{'='*50}")
    print(f"{Colors.CYAN}Time Taken : {Colors.WHITE}{time_taken:.2f} seconds")
    print(f"{Colors.CYAN}Words Per Minute (WPM) : {Colors.WHITE}{wpm}")
    print(f"{Colors.CYAN}Accuracy : {Colors.WHITE}{accuracy}%")
    print(f"{Colors.CYAN}Correct Characters : {Colors.WHITE}{correct_chars}/{total_chars}")
    
    # performance feedback
    if wpm >= 60 and accuracy >= 95:
        print(f"{Colors.GREEN}{Colors.BOLD}EXCELLENT! You're a typing master!{Colors.END}")
    elif wpm >= 40 and accuracy >= 90:
        print(f"{Colors.YELLOW}{Colors.BOLD}GOOD! Keep practicing to improve!{Colors.END}")
    elif wpm >= 25 and accuracy >= 80:
        print(f"{Colors.BLUE}{Colors.BOLD}NOT BAD! Room for improvement!{Colors.END}")
    else:
        print(f"{Colors.RED}{Colors.BOLD}KEEP PRACTICING! You'll get better!{Colors.END}")
    
    print(f"{'='*50}")
    
    return {
        'wpm':wpm,
        'accuracy':accuracy,
        'time':time_taken,
        'correct_chars':correct_chars,
        'total_chars':total_chars,
        'text_length':len(text)
    }

class Statistics :
    """class to handle user statistics"""
    
    def __init__(self) :
        self.tests_taken=0
        self.total_wpm=0
        self.total_accuracy=0
        self.best_wpm=0
        self.best_accuracy=0
        self.difficulty_stats=defaultdict(list)
    
    def add_result(self,result,difficulty) :
        """add a test result to statistics"""
        self.tests_taken+=1
        self.total_wpm+=result['wpm']
        self.total_accuracy+=result['accuracy']
        
        if result['wpm'] > self.best_wpm :
            self.best_wpm=result['wpm']
        
        if result['accuracy'] > self.best_accuracy :
            self.best_accuracy = result['accuracy']
        
        self.difficulty_stats[difficulty].append(result)
    
    def display_stats(self) :
        """display comprehensive statistics"""
        clear_screen()
        print_header()
        
        if self.tests_taken == 0 :
            print(f"{Colors.YELLOW}No tests taken yet! Take a test to see your statistics.{Colors.END}")
            input(f"\n{Colors.YELLOW}Press ENTER to return to menu...........{Colors.END}")
            return
        
        avg_wpm=self.total_wpm / self.tests_taken
        avg_accuracy=self.total_accuracy / self.tests_taken
        
        print(f"{Colors.BOLD}YOUR TYPING STATISTICS :{Colors.END}")
        print(f"{'='*50}")
        print(f"{Colors.CYAN}Tests Taken : {Colors.WHITE}{self.tests_taken}")
        print(f"{Colors.CYAN}Average WPM : {Colors.WHITE}{avg_wpm:.2f}")
        print(f"{Colors.CYAN}Average Accuracy : {Colors.WHITE}{avg_accuracy:.2f}%")
        print(f"{Colors.CYAN}Best WPM : {Colors.WHITE}{self.best_wpm:.2f}")
        print(f"{Colors.CYAN}Best Accuracy : {Colors.WHITE}{self.best_accuracy:.2f}%")
        
        print(f"\n{Colors.BOLD}DIFFICULTY BREAKDOWN :{Colors.END}")
        for difficulty , results in self.difficulty_stats.items() :
            if results :
                avg_diff_wpm = sum(r['wpm'] for r in results) / len(results)
                avg_diff_acc = sum(r['accuracy'] for r in results) / len(results)
                print(f"{Colors.YELLOW}{difficulty.capitalize()}: {Colors.WHITE}{len(results)} tests, "
                      f"Avg WPM : {avg_diff_wpm:.2f} , Avg Accuracy : {avg_diff_acc:.2f}%")
        
        print(f"{'='*50}")
        input(f"\n{Colors.YELLOW}Press ENTER to return to menu.............{Colors.END}")

def main() :

    """main-application-function"""
    stats=Statistics()
    sample_texts=get_sample_texts()
    
    while True :
        clear_screen()
        print_header()
        display_menu()
        
        try :
            choice=input(f"{Colors.WHITE}Enter your choice (1-7) : {Colors.END}").strip()
            
            if choice=='1' :
                text=random.choice(sample_texts['easy'])
                result=conduct_typing_test(text)
                stats.add_result(result,'easy')
                
            elif choice=='2' :
                text=random.choice(sample_texts['medium'])
                result=conduct_typing_test(text)
                stats.add_result(result,'medium')
                
            elif choice=='3' :
                text=random.choice(sample_texts['hard'])
                result=conduct_typing_test(text)
                stats.add_result(result,'hard')
                
            elif choice=='4' :
                all_texts=[]
                for difficulty_texts in sample_texts.values() :
                    all_texts.extend(difficulty_texts)
                text=random.choice(all_texts)

                # determine's difficulty
                difficulty='random'
                for diff , texts in sample_texts.items() :
                    if text in texts :
                        difficulty=diff
                        break
                result=conduct_typing_test(text)
                stats.add_result(result , difficulty)
                
            elif choice=='5':
                stats.display_stats()
                continue
                
            elif choice=='6' :
                display_instructions()
                continue
                
            elif choice=='7' :
                clear_screen()
                print(f"{Colors.GREEN}{Colors.BOLD}Thank you for using Typing Speed Tester!{Colors.END}")
                print(f"{Colors.CYAN}Keep practicing to improve your typing skills!{Colors.END}")
                sys.exit(0)
                
            else :
                print(f"{Colors.RED}Invalid choice! Please enter a number between 1-7.{Colors.END}")
                input(f"{Colors.YELLOW}Press ENTER to continue.................{Colors.END}")
                continue
            
            # ask if user wants to continue after a test
            print(f"\n{Colors.YELLOW}Would you like to take another test? (y/n) : {Colors.END}", end='')
            continue_choice=input().strip().lower()
            if continue_choice not in ['y', 'yes', '']:
                break
                
        except KeyboardInterrupt :
            clear_screen()
            print(f"\n{Colors.GREEN}Thank you for using Typing Speed Tester!{Colors.END}")
            sys.exit(0)
        except Exception as e :
            print(f"{Colors.RED}An error occurred : {str(e)}{Colors.END}")
            input(f"{Colors.YELLOW}Press ENTER to continue...............{Colors.END}")

main()

# END OF CODE