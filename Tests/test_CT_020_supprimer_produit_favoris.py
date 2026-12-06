import time

import allure
from PagesProject.HomePage import HomePage
from PagesProject.LoginPage import LoginPage
from PagesProject.FicheProduitPage import FicheProduitPage
from PagesProject.FavorisPage import FavorisPage


@allure.feature('Favorites')
@allure.story('US-FAVORITES')
@allure.description('supprimer un produit des favoris')
def test_supprimer_un_produit_des_favoris(setup, credentials_user):
    home_page = HomePage(setup)
    login_page = LoginPage(setup)
    favoris_page = FavorisPage(setup)

    with  allure.step('connexion'):
        home_page.cliquer_sur_se_connecter()
        login_page.remplir_les_credentials(credentials_user["email"],credentials_user["password"])
        login_page.cliquer_sur_bouton_connexion()
        home_page.verifier_redirection_vers_page_mon_compte()
        home_page.cliquer_sur_le_bouton_accueil()

    with allure.step('suppression produit des favoris'):
        home_page.ouvrir_menu_user()
        home_page.ouvrir_page_favoris()
        favoris_page.supprimer_produit_favoris()
        favoris_page.verifier_suppression_produit()





