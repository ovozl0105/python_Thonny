class Humean1():
    def set_name_like(self, age, like):
        self.age = age
        self.like = like
    
    def info(self):
        print(f"나이:{self.age} 좋아하는것:{self.like}")


jang = Humean1()
lee = Humean1()

jang.set_name_like(15,"apple")
jang.info()

lee.set_name_like(10,"banana")
lee.info()