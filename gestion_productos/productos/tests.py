from django.test import TestCase, Client
from django.contrib.auth.models import User, Permission, Group
from .models import Producto

class AdminPermisosTest(TestCase):
    def setUp(self):
        # crear producto
        self.producto = Producto.objects.create(nombre='P1', precio=100, stock=5)
        # usuario gestor (add/change, no delete)
        self.gestor = User.objects.create_user('gest', password='pass')
        self.gestor.is_staff = True
        self.gestor.save()
        # permisos
        perm_add = Permission.objects.get(codename='add_producto')
        perm_change = Permission.objects.get(codename='change_producto')
        self.gestor.user_permissions.add(perm_add, perm_change)
        # usuario adminlocal con delete
        self.adminlocal = User.objects.create_user('adm', password='pass')
        self.adminlocal.is_staff = True
        self.adminlocal.save()
        perm_delete = Permission.objects.get(codename='delete_producto')
        self.adminlocal.user_permissions.add(perm_delete)

    def test_gestor_no_puede_borrar(self):
        c = Client()
        c.login(username='gest', password='pass')
        # intentar borrar vía admin: normalmente admin usa /admin/store/producto/<id>/delete/
        url = f'/admin/store/producto/{self.producto.pk}/delete/'
        resp = c.get(url)
        # gestor debe ver permiso denegado (302 redir o 403); comprobar código distinto de 200
        self.assertNotEqual(resp.status_code, 200)

    def test_admin_si_puede_borrar(self):
        c = Client()
        c.login(username='adm', password='pass')
        url = f'/admin/store/producto/{self.producto.pk}/delete/'
        resp = c.get(url)
        # admin con delete deberá ver la página 200 (confirmación) o poder postear para borrar
        self.assertIn(resp.status_code, (200, 302))
