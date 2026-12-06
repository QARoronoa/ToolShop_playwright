from playwright.sync_api import Page, expect

from PagesProject.BasePage import BasePage


class HomePage(BasePage):
    def __init__(self,page: Page):
        super().__init__(page)

    #locators
        self.bouton_se_connecter = self.page.locator(".nav-link").nth(3)
        self.titre_page = self.page.locator('//h1[@data-test="page-title"]')
        self.barre_de_recherche = self.page.locator('#search-query')
        self.bouton_rechercher = self.page.get_by_role("button", name="Rechercher ")
        self.article_rechercher = self.page.locator('//span[normalize-space()="hammer"]')
        self.message_no_results = self.page.locator("//div[@data-test='no-results']")
        self.prix_article = self.page.locator('span[data-test="product-price"]')
        self.bouton_accueil = self.page.get_by_role("link", name="Accueil")
        self.bouton_panier = self.page.locator('a[aria-label="cart"]')
        self.menu_user = self.page.locator("#menu")
        self.menu_favoris = self.page.get_by_role("link", name="Mes favoris")

    #methodes

    def cliquer_sur_se_connecter(self):
        self.cliquer_sur_un_element(self.bouton_se_connecter)

    def verifier_redirection_vers_page_mon_compte(self):
        titre = self.capturer_du_text_du_champ(self.titre_page)
        assert titre == "Mon compte"

    def saisir_un_article_dans_la_barre_de_recherche(self, article):
        self.saisir_du_text_dans_le_champ(self.barre_de_recherche, article)

    def cliquer_sur_le_bouton_rechercher(self):
        self.cliquer_sur_un_element(self.bouton_rechercher)

    def verifier_que_larticle_rechercher_est_visible(self, article):
        expect(self.article_rechercher).to_have_text(article)

    def verifier_la_presence_du_message_aucun_produit_trouve(self):
        expect(self.message_no_results).to_have_text("Aucun produit trouvé.")

    def ouvrir_fiche_produit(self, article):
        self.page.locator('.card-body', has_text=article).click()

    def cocher_une_categorie(self, name):
        categorie = self.page.get_by_role("checkbox", name=name)
        categorie.click()
        expect(categorie).to_be_checked()

    def decocher_une_categorie(self, name):
        categorie = self.page.get_by_role("checkbox", name=name)
        categorie.uncheck()
        expect(categorie).not_to_be_checked()

    def trier_par_prix_croissant(self):
        self.page.select_option('//select[@data-test="sort"]', value="price,asc")

    def trier_par_prix_decroissant(self):
        self.page.select_option('//select[@data-test="sort"]', value="price,desc")
    def verifier_le_trix(self, numero, prix_attendu):
        prix = self.prix_article.nth(numero)
        expect(prix).to_have_text(prix_attendu)
        print(prix_attendu)

    def cliquer_sur_le_bouton_accueil(self):
        self.cliquer_sur_un_element(self.bouton_accueil)

    def cliquer_sur_le_bouton_panier(self):
        self.cliquer_sur_un_element(self.bouton_panier)

    def ouvrir_menu_user(self):
        self.cliquer_sur_un_element(self.menu_user)

    def ouvrir_page_favoris(self):
        self.cliquer_sur_un_element(self.menu_favoris)

