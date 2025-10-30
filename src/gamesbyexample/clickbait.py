import tkinter as tk
from tkinter import messagebox, ttk
import random
from typing import List

# Data from your code
OBJECT_PRONOUNS = ['Her', 'Him', 'Them']
POSSESIVE_PRONOUNS = ['Her', 'His', 'Their']
PERSONAL_PRONOUNS = ['She', 'He', 'They']
STATES = ['California', 'Texas', 'Florida', 'New York', 'Pennsylvania',
          'Illinois', 'Ohio', 'Georgia', 'North Carolina', 'Michigan']
NOUNS = ['Athlete', 'Clown', 'Shovel', 'Paleo Diet', 'Doctor', 'Parent',
         'Cat', 'Dog', 'Chicken', 'Robot', 'Video Game', 'Avocado',
         'Plastic Straw', 'Serial Killer', 'Telephone Psychic']
PLACES = ['House', 'Attic', 'Bank Deposit Box', 'School', 'Basement',
          'Workplace', 'Donut Shop', 'Apocalypse Bunker']
WHEN = ['Soon', 'This Year', 'Later Today', 'RIGHT NOW', 'Next Week']
WEBSITES = ['wobsite', 'blag', 'Facebuuk', 'Googles', 'Facesbook', 'Tweedie', 'Pastagram']

class ModernClickbaitApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🔥 Viral Headline Generator 2.0")
        self.geometry("700x600")
        self.resizable(True, True)
        self.configure(bg='#2C2C2C')
        
        # Modern color scheme
        self.colors = {
            'bg': '#2C2C2C',
            'card_bg': '#3A3A3A',
            'accent': '#FF6B35',
            'secondary': '#4ECDC4',
            'text': '#FFFFFF',
            'text_secondary': '#CCCCCC'
        }
        
        self.headlines = []
        self.setup_styles()
        self.create_widgets()

    def setup_styles(self):
        """Configure custom styles for ttk widgets"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure styles
        style.configure('Accent.TButton',
                       background=self.colors['accent'],
                       foreground=self.colors['text'],
                       borderwidth=0,
                       focuscolor='none')
        style.configure('Secondary.TButton',
                       background=self.colors['secondary'],
                       foreground=self.colors['text'],
                       borderwidth=0)
        style.configure('Card.TFrame',
                       background=self.colors['card_bg'])
        style.configure('Title.TLabel',
                       background=self.colors['bg'],
                       foreground=self.colors['text'],
                       font=('Arial', 16, 'bold'))
        style.configure('Subtitle.TLabel',
                       background=self.colors['bg'],
                       foreground=self.colors['text_secondary'],
                       font=('Arial', 11))

    def create_widgets(self):
        # Header section
        header_frame = tk.Frame(self, bg=self.colors['bg'], pady=20)
        header_frame.pack(fill='x', padx=20)
        
        # Title with emoji
        title_label = tk.Label(header_frame,
                             text="🔥 Viral Headline Generator 2.0",
                             font=('Arial', 20, 'bold'),
                             fg=self.colors['accent'],
                             bg=self.colors['bg'])
        title_label.pack()
        
        subtitle_label = tk.Label(header_frame,
                                text="Generate click-worthy headlines that drive traffic!",
                                font=('Arial', 12),
                                fg=self.colors['text_secondary'],
                                bg=self.colors['bg'])
        subtitle_label.pack(pady=(5, 0))

        # Main card container
        main_card = tk.Frame(self, bg=self.colors['card_bg'], padx=25, pady=20, relief='flat')
        main_card.pack(fill='both', expand=True, padx=20, pady=10)

        # Input section
        input_frame = tk.Frame(main_card, bg=self.colors['card_bg'])
        input_frame.pack(fill='x', pady=(0, 15))

        # Number of headlines input
        input_label = tk.Label(input_frame,
                             text="Number of headlines to generate:",
                             font=('Arial', 11, 'bold'),
                             fg=self.colors['text'],
                             bg=self.colors['card_bg'])
        input_label.pack(anchor='w')

        input_subframe = tk.Frame(input_frame, bg=self.colors['card_bg'])
        input_subframe.pack(fill='x', pady=(8, 0))

        self.num_entry = tk.Entry(input_subframe,
                                width=8,
                                font=('Arial', 12),
                                justify='center',
                                bg='#4A4A4A',
                                fg=self.colors['text'],
                                insertbackground=self.colors['text'],
                                relief='flat')
        self.num_entry.pack(side='left')
        self.num_entry.insert(0, "5")

        # Buttons container
        buttons_frame = tk.Frame(main_card, bg=self.colors['card_bg'])
        buttons_frame.pack(fill='x', pady=(0, 20))

        # Generate button
        gen_btn = tk.Button(buttons_frame,
                          text="🎯 Generate Headlines",
                          command=self.generate_headlines,
                          font=('Arial', 11, 'bold'),
                          bg=self.colors['accent'],
                          fg='white',
                          relief='flat',
                          padx=20,
                          pady=10,
                          cursor='hand2')
        gen_btn.pack(side='left', padx=(0, 10))

        # Save button
        save_btn = tk.Button(buttons_frame,
                           text="💾 Save to File",
                           command=self.save_headlines,
                           font=('Arial', 11),
                           bg=self.colors['secondary'],
                           fg='white',
                           relief='flat',
                           padx=20,
                           pady=10,
                           cursor='hand2')
        save_btn.pack(side='left', padx=(0, 10))

        # Copy button
        copy_btn = tk.Button(buttons_frame,
                           text="📋 Copy All",
                           command=self.copy_headlines,
                           font=('Arial', 11),
                           bg='#9C27B0',
                           fg='white',
                           relief='flat',
                           padx=20,
                           pady=10,
                           cursor='hand2')
        copy_btn.pack(side='left')

        # Results section
        results_label = tk.Label(main_card,
                               text="✨ Generated Headlines:",
                               font=('Arial', 12, 'bold'),
                               fg=self.colors['text'],
                               bg=self.colors['card_bg'])
        results_label.pack(anchor='w', pady=(10, 8))

        # Text widget with scrollbar
        text_frame = tk.Frame(main_card, bg=self.colors['card_bg'])
        text_frame.pack(fill='both', expand=True)

        # Add scrollbar
        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side='right', fill='y')

        self.text = tk.Text(text_frame,
                          height=12,
                          wrap="word",
                          font=('Arial', 10),
                          bg='#4A4A4A',
                          fg=self.colors['text'],
                          insertbackground=self.colors['text'],
                          selectbackground=self.colors['accent'],
                          relief='flat',
                          padx=15,
                          pady=15,
                          yscrollcommand=scrollbar.set)
        self.text.pack(side='left', fill='both', expand=True)
        scrollbar.config(command=self.text.yview)

        # Footer
        footer_frame = tk.Frame(self, bg=self.colors['bg'], pady=10)
        footer_frame.pack(fill='x', side='bottom')
        
        footer_label = tk.Label(footer_frame,
                              text="💡 Pro Tip: Use these headlines for social media, blogs, or marketing campaigns!",
                              font=('Arial', 9),
                              fg=self.colors['text_secondary'],
                              bg=self.colors['bg'])
        footer_label.pack()

        # Bind Enter key to generate headlines
        self.bind('<Return>', lambda e: self.generate_headlines())

    def generate_headlines(self):
        self.text.delete('1.0', tk.END)
        try:
            count = int(self.num_entry.get())
            if count <= 0:
                raise ValueError
            if count > 20:
                messagebox.showwarning("Too many", "Generating 20 headlines maximum.")
                count = 20
                self.num_entry.delete(0, tk.END)
                self.num_entry.insert(0, "20")
        except ValueError:
            messagebox.showerror("Invalid input", "❌ Please enter a positive whole number.")
            return

        # Add loading animation
        self.text.insert(tk.END, "🎬 Generating viral headlines...\n\n")
        self.update()

        self.headlines = [self.generate_random_headline() for _ in range(count)]
        
        # Clear and display with formatting
        self.text.delete('1.0', tk.END)
        for i, headline in enumerate(self.headlines, 1):
            # Add different emojis based on position
            emoji = "🔥" if i == 1 else "🚀" if i == 2 else "💫" if i == 3 else "📈"
            self.text.insert(tk.END, f"{emoji} Headline #{i}:\n", 'bold')
            self.text.insert(tk.END, f"   {headline}\n\n")
        
        # Configure tags for formatting
        self.text.tag_configure('bold', font=('Arial', 10, 'bold'), foreground=self.colors['accent'])
        
        # Add footer message
        website = random.choice(WEBSITES)
        when = random.choice(WHEN).lower()
        self.text.insert(tk.END, f"\n💡 Post these to {website} {when} for maximum engagement!", 'footer')
        self.text.tag_configure('footer', font=('Arial', 9, 'italic'), foreground=self.colors['secondary'])

    def save_headlines(self):
        if not self.headlines:
            messagebox.showinfo("Info", "📝 No headlines to save. Generate some first!")
            return
        
        filename = "viral_headlines.txt"
        try:
            with open(filename, 'a', encoding='utf-8') as file:
                file.write("=" * 50 + "\n")
                file.write(f"Viral Headlines - {self.get_timestamp()}\n")
                file.write("=" * 50 + "\n")
                for i, headline in enumerate(self.headlines, 1):
                    file.write(f"{i}. {headline}\n")
                file.write("\n" + "=" * 50 + "\n\n")
            messagebox.showinfo("✅ Saved", f"Headlines saved to {filename}")
        except Exception as e:
            messagebox.showerror("❌ Error", f"Failed to save file:\n{e}")

    def copy_headlines(self):
        if not self.headlines:
            messagebox.showinfo("Info", "📋 No headlines to copy. Generate some first!")
            return
        
        headlines_text = "\n".join([f"{i+1}. {headline}" for i, headline in enumerate(self.headlines)])
        self.clipboard_clear()
        self.clipboard_append(headlines_text)
        messagebox.showinfo("✅ Copied", "All headlines copied to clipboard!")

    def get_timestamp(self):
        from datetime import datetime
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def generate_random_headline(self):
        clickbait_type = random.randint(1, 10)
        if clickbait_type == 1:
            return self.generate_are_millenials_killing_headline()
        elif clickbait_type == 2:
            return self.generate_what_you_dont_know_headline()
        elif clickbait_type == 3:
            return self.generate_big_companies_hate_her_headline()
        elif clickbait_type == 4:
            return self.generate_you_wont_believe_headline()
        elif clickbait_type == 5:
            return self.generate_dont_want_you_to_know_headline()
        elif clickbait_type == 6:
            return self.generate_gift_idea_headline()
        elif clickbait_type == 7:
            return self.generate_reasons_why_headline()
        elif clickbait_type == 8:
            return self.generate_job_automated_headline()
        elif clickbait_type == 9:
            return self.generate_shocking_truth_headline()
        elif clickbait_type == 10:
            return self.generate_secret_revealed_headline()

    # Headline generator methods
    def generate_are_millenials_killing_headline(self):
        noun = random.choice(NOUNS)
        return f"Are Millennials Killing the {noun} Industry? 🤔"

    def generate_what_you_dont_know_headline(self):
        noun = random.choice(NOUNS)
        plural_noun = random.choice(NOUNS) + 's'
        when = random.choice(WHEN)
        return f"Without This {noun}, {plural_noun} Could Kill You {when} ⚠️"

    def generate_big_companies_hate_her_headline(self):
        pronoun = random.choice(OBJECT_PRONOUNS)
        state = random.choice(STATES)
        noun1 = random.choice(NOUNS)
        noun2 = random.choice(NOUNS)
        return f"Big Companies Hate {pronoun}! See How This {state} {noun1} Invented a Cheaper {noun2} 💡"

    def generate_you_wont_believe_headline(self):
        state = random.choice(STATES)
        noun = random.choice(NOUNS)
        pronoun = random.choice(POSSESIVE_PRONOUNS)
        place = random.choice(PLACES)
        return f"You Won't Believe What This {state} {noun} Found in {pronoun} {place} 🤯"

    def generate_dont_want_you_to_know_headline(self):
        plural_noun1 = random.choice(NOUNS) + 's'
        plural_noun2 = random.choice(NOUNS) + 's'
        return f"What {plural_noun1} Don't Want You To Know About {plural_noun2} 🤫"

    def generate_gift_idea_headline(self):
        number = random.randint(7, 15)
        noun = random.choice(NOUNS)
        state = random.choice(STATES)
        return f"{number} Gift Ideas to Give Your {noun} From {state} 🎁"

    def generate_reasons_why_headline(self):
        number1 = random.randint(3, 19)
        plural_noun = random.choice(NOUNS) + 's'
        number2 = random.randint(1, number1)
        return (f"{number1} Reasons Why {plural_noun} Are More Interesting Than You Think "
                f"(Number {number2} Will Surprise You!) 🎯")

    def generate_job_automated_headline(self):
        state = random.choice(STATES)
        noun = random.choice(NOUNS)
        i = random.randint(0, 2)
        pronoun1 = POSSESIVE_PRONOUNS[i]
        pronoun2 = PERSONAL_PRONOUNS[i]
        if pronoun1 == 'Their':
            return f"This {state} {noun} Didn't Think Robots Would Take {pronoun1} Job. {pronoun2} Were Wrong. 🤖"
        else:
            return f"This {state} {noun} Didn't Think Robots Would Take {pronoun1} Job. {pronoun2} Was Wrong. 🤖"

    def generate_shocking_truth_headline(self):
        noun = random.choice(NOUNS)
        place = random.choice(PLACES)
        return f"The Shocking Truth About {noun}s Hidden in Your {place} 💥"

    def generate_secret_revealed_headline(self):
        state = random.choice(STATES)
        plural_noun = random.choice(NOUNS) + 's'
        return f"Secret Revealed: Why {state} {plural_noun} Are Taking Over the World 🌍"


if __name__ == "__main__":
    app = ModernClickbaitApp()
    app.mainloop()