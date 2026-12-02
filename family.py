class father:
    def get_father_name(self):
        print("in parent class father")
        return "sujit"
    
class daughter(father):
    def info(self):
        f_name = super().get_father_name()
        d_name = self.get_daughter_name()
        print("sawari is daughter of", f_name)

print("Daughter Name:", daughter().info())            
print("Father Name:", daughter().get_father_name())

