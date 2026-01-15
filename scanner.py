# Ma liste noire d'IP Pirates 
blacklist = ["192.168.1.50", "10.0.0.7", "172.16.0.254"]

print ("--- Système de Détection d'Intrusion ---")
ip_tentative = input ("IP qui tente de se connecter : ")

# On vérifie si l'IP est dans la liste
if ip- tentative in blacklist
	print (f"! ALERTE : L'IP"{ip_tentative} est bloquée ! Tentative d'intrusion détecté
else : 
	print (f"V  Accès autorisé pour l'IP  {ip_tentative}.")

