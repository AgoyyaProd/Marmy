-- 0107 — Suppression de son compte par l'utilisateur (droit à l'effacement, RGPD).
--
-- public.delete_my_account() supprime le compte de l'utilisateur connecté, en une transaction :
--   - chaque foyer dont il est le seul membre est supprimé avec toutes ses données (stock et
--     son journal compris : le journal n'est effacé qu'avec son foyer, voir 0006) ;
--   - dans un foyer partagé dont il est le seul propriétaire, la propriété passe au membre
--     le plus ancien : le foyer et ses données restent aux autres membres ;
--   - les invitations adressées à son e-mail sont supprimées (l'adresse n'est plus gardée) ;
--   - enfin le compte (auth.users) : profil, adhésions et invitations envoyées suivent en
--     cascade ; ailleurs l'auteur d'une ligne devient inconnu (on delete set null).
-- Un administrateur du catalogue ne peut pas se supprimer ainsi (éviter de perdre l'accès
-- d'administration par erreur) : suppression manuelle.

create function public.delete_my_account()
returns void
language plpgsql
security definer
set search_path = ''
as $$
declare
  v_uid uuid := (select auth.uid());
  v_email text;
  m record;
begin
  if v_uid is null then
    raise exception 'Connexion requise.' using errcode = '42501';
  end if;
  if exists (select 1 from public.app_admins a where a.user_id = v_uid) then
    raise exception 'Compte administrateur : suppression manuelle uniquement.'
      using errcode = 'AP403';
  end if;
  select u.email into v_email from auth.users u where u.id = v_uid;

  for m in
    select hm.household_id, hm.role from public.household_members hm where hm.user_id = v_uid
  loop
    if not exists (
      select 1 from public.household_members o
      where o.household_id = m.household_id and o.user_id <> v_uid
    ) then
      delete from public.households h where h.id = m.household_id;
    elsif m.role = 'owner' and not exists (
      select 1 from public.household_members o
      where o.household_id = m.household_id and o.user_id <> v_uid and o.role = 'owner'
    ) then
      update public.household_members hm set role = 'owner'
      where (hm.household_id, hm.user_id) = (
        select o.household_id, o.user_id from public.household_members o
        where o.household_id = m.household_id and o.user_id <> v_uid
        order by o.joined_at, o.user_id
        limit 1
      );
    end if;
  end loop;

  if v_email is not null then
    delete from public.household_invitations i where lower(i.email::text) = lower(v_email);
  end if;

  delete from auth.users u where u.id = v_uid;
end;
$$;
revoke all on function public.delete_my_account() from public, anon;
grant execute on function public.delete_my_account() to authenticated;
