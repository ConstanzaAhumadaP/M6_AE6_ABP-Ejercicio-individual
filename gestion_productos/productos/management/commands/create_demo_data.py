from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission, User
from django.contrib.contenttypes.models import ContentType
from productos.models import Producto


class Command(BaseCommand):
    help = 'Crea grupos y usuarios demo con permisos'

    def handle(self, *args, **options):
        ct = ContentType.objects.get_for_model(Producto)
        perm_add = Permission.objects.get(codename='add_producto', content_type=ct)
        perm_change = Permission.objects.get(codename='change_producto', content_type=ct)
        perm_delete = Permission.objects.get(codename='delete_producto', content_type=ct)
        # Grupo Administradores: add/change/delete
        admin_group, _ = Group.objects.get_or_create(name='Administradores')
        admin_group.permissions.set([perm_add, perm_change, perm_delete])
        # Grupo Gestores: add/change (no delete)
        gestores_group, _ = Group.objects.get_or_create(name='Gestores de Productos')
        gestores_group.permissions.set([perm_add, perm_change])
        # Crear usuarios demo
        if not User.objects.filter(username='gestor1').exists():
            u = User.objects.create_user('gestor1', password='GestorPass1')
            u.is_staff = True
            u.save()
            gestores_group.user_set.add(u)
        if not User.objects.filter(username='adminlocal').exists():
            a = User.objects.create_user('adminlocal', password='AdminLocal1')
            a.is_staff = True
            a.save()
            admin_group.user_set.add(a)
        self.stdout.write(self.style.SUCCESS('Grupos y usuarios demo creados.'))
