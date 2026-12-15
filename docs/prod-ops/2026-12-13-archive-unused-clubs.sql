begin;
-- Owner's consent 13.12.2026: only two real clubs (books "Кітап талқы", english "Speaking Club / Til-Talk").
update public.community_directions set is_active = false where id in ('sport', 'art', 'networking');
select private.audit('DIRECTION_ARCHIVE', 'direction', d, '{"by":"Claude, owner consent 13.12.2026"}'::jsonb)
  from unnest(array['sport', 'art', 'networking']) d;
-- "5 visits" achievements of every archived direction (legacy ids are not ach-dir-<id>, so the admin button missed them).
update public.achievements set is_active = false
 where rule ->> 'direction' in ('arabic', 'intellect', 'sport', 'art', 'networking');
-- Achievements that cannot be earned with two clubs: Zerde prize, Tarlan run, "4 different directions".
update public.achievements set is_active = false
 where id in ('ach-knowledge-seeker', 'ach-tarlan-runner', 'ach-explorer');
select private.audit('ACHIEVEMENT_DISABLE', 'achievement', a, '{"by":"Claude, owner consent 13.12.2026","reason":"club does not exist"}'::jsonb)
  from unnest(array['ach-artist','ach-calligrapher','ach-networker','ach-sport-regular','ach-zerde-regular','ach-knowledge-seeker','ach-tarlan-runner','ach-explorer']) a;
-- Forum sections of clubs that do not exist (only if they have no topics).
delete from public.forum_categories c
 where c.id in ('arabic', 'sport', 'art', 'intellect')
   and not exists (select 1 from public.forum_topics t where t.category_id = c.id);
select private.audit('FORUM_CATEGORY_DELETE', 'forum_category', c, '{"by":"Claude, owner consent 13.12.2026"}'::jsonb)
  from unnest(array['arabic', 'sport', 'art', 'intellect']) c;
commit;
