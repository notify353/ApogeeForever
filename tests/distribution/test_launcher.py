"""Generated launcher contract, source pins, family isolation and Era upgrade safety."""
import copy
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'scripts'))
import distribution as d
import dual_distribution as dual
import era_distribution as era
import migrate_distribution as m
import support_distribution as support
import install_dual_distribution as installer
import publish_distribution as publisher

SOURCES=Path(os.environ.get('APOGEE_SOURCES_ROOT','C:/Dev/WoW'))
CHILDREN=Path(os.environ.get('APOGEE_CHILD_WORKTREES',str(ROOT.parent)))
FUTURE_CHILDREN=Path(os.environ.get("APOGEE_FUTURE_CHILD_WORKTREES",str(CHILDREN)))
class LauncherTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.era=era.read_lock()
        cls.future=d.read_lock(ROOT/'distribution/future-launcher.lock.json')
        cls.payload=era.family_files(cls.era,SOURCES)[0] if os.environ.get('APOGEE_TEST_TARGET')!='forever' else None

    def test_dev_startup_diagnostics(self):
        files, changes = dual.family_files(self.future, SOURCES, 'DEV')
        with tempfile.TemporaryDirectory() as folder:
            m.put(folder, files)
            subprocess.run(['lua', str(ROOT/'tests/distribution/dev_diagnostics.lua'), folder,
                            str(FUTURE_CHILDREN/'ApogeeEssentials/tests/launcher_mock.lua')], check=True)

        previous = copy.deepcopy(self.future)
        digest = previous.pop('devDiagnosticsSha256')
        target = 'ApogeePartyHealthBarsDev/SharedUI/ApogeeUIDev.lua'
        self.assertEqual(changes[target]['devDiagnosticsSha256'], digest)
        plain = dual.family_files(previous, SOURCES, 'DEV')[0]
        self.assertEqual(files.keys(), plain.keys())
        self.assertEqual([p for p in files if plain[p] != files[p]], [target])
        self.assertTrue(files[target].startswith(plain[target]))
        self.assertEqual(dual.family_files(self.future, SOURCES, 'PROD'),
                         dual.family_files(previous, SOURCES, 'PROD'))
        with self.assertRaisesRegex(ValueError, 'DEV diagnostics'):
            dual.family_files(dict(self.future, devDiagnosticsSha256='0'*64), SOURCES, 'DEV')

    def test_current_forever_review_is_quiet_in_generated_clients(self):
        reviewed = self.future['client']['reviewedBuild'].rsplit('.', 1)[-1]
        for family in ('PROD', 'DEV'):
            files = dual.family_files(self.future, SOURCES, family)[0]
            with tempfile.TemporaryDirectory() as folder:
                m.put(folder, files)
                for child in ('ApogeeHeals', 'ApogeeKeybinds', 'ApogeeEssentials', 'ApogeeGroupAlert'):
                    name = child + ('Dev' if family == 'DEV' else '')
                    with self.subTest(family=family, child=child):
                        subprocess.run(['lua', str(ROOT/'tests/distribution/client_identity.lua'),
                                        str(Path(folder)/name), name, reviewed, reviewed], check=True)

    def test_generated_behavior_all_targets(self):
        for target,family in [(target,family) for target in ('era','forever-offline') for family in ('PROD','DEV')]:
            selected=os.environ.get('APOGEE_TEST_TARGET')
            if selected and target != ('era' if selected=='classic-era' else 'forever-offline'): continue
            files=(era.family_files(self.era,SOURCES,family) if target=='era'
                   else dual.family_files(self.future,SOURCES,family))[0]
            with self.subTest(target=target,family=family),tempfile.TemporaryDirectory() as folder:
                children = CHILDREN if target=="era" else FUTURE_CHILDREN
                m.put(folder,files)
                name='ApogeeUI'+('Dev' if family=='DEV' else '')
                master=d.MARKER+('Dev' if family=='DEV' else '')
                env=os.environ.copy(); env.update(APOGEE_UI_ROOT=str(Path(folder)/master/'SharedUI'),APOGEE_UI_NAME=name,APOGEE_UI_ADDON=master,APOGEE_COMPONENTS_ROOT=folder)
                subprocess.run(['lua','tests/launcher_spec.lua'],cwd=children/'ApogeeEssentials',env=env,check=True)
                essentials='ApogeeEssentials'+('Dev' if family=='DEV' else '')
                env.update(APOGEE_ESSENTIALS_RUNTIME_ROOT=str(Path(folder)/essentials),
                           APOGEE_ESSENTIALS_RUNTIME_NAME=essentials, APOGEE_ESSENTIALS_TEST_ERA='1' if target=='era' else '0')
                subprocess.run(['lua','tests/startup_refresh_spec.lua'],cwd=children/'ApogeeEssentials',env=env,check=True)
                subprocess.run(['lua','tests/quest_text_spec.lua'],cwd=children/'ApogeeEssentials',env=env,check=True)
                if (children/'ApogeeEssentials/tests/quest_objectives_spec.lua').is_file():
                    subprocess.run(['lua','tests/quest_objectives_spec.lua'],cwd=children/'ApogeeEssentials',env=env,check=True)
                if target != 'era' and (children/'ApogeeEssentials/tests/fade_access_spec.lua').is_file():
                    subprocess.run(['lua','tests/fade_access_spec.lua'],cwd=children/'ApogeeEssentials',env=env,check=True)
                subprocess.run(['lua','tests/strafe_defaults_spec.lua'],cwd=children/'ApogeeEssentials',env=env,check=True)
                if (children/'ApogeeEssentials/tests/focus_sound_spec.lua').is_file():
                    subprocess.run(['lua','tests/focus_sound_spec.lua'],cwd=children/'ApogeeEssentials',env=env,check=True)
                for component in ('ApogeeHeals','ApogeeKeybinds'):
                    subprocess.run(['lua',str(ROOT/'tests/distribution/position_reset.lua'),folder,family,target,component],
                                   cwd=children/component,env=env,check=True)
                    subprocess.run(['lua',str(ROOT/'tests/distribution/startup_edges.lua'),folder,family,target,component],
                                   cwd=children/component,env=dict(env,APOGEE_KEYBINDS_TEST_SIMULATED='1'),check=True)
                subprocess.run(['lua',str(ROOT/'tests/distribution/launcher_gate.lua'),folder,family,target,
                                str(children/'ApogeeEssentials/tests/launcher_mock.lua')],check=True)
                heals='ApogeeHeals'+('Dev' if family=='DEV' else '')
                env.update(APOGEE_HEALS_RUNTIME_ROOT=str(Path(folder)/heals),
                           APOGEE_HEALS_RUNTIME_NAME=heals, APOGEE_HEALS_TEST_ERA='1' if target=='era' else '0')
                subprocess.run(['lua','tests/healing_defaults_spec.lua'],cwd=children/'ApogeeHeals',env=env,check=True)
                if target != 'era':
                    subprocess.run(['lua','tests/dual_spec_spec.lua'],cwd=children/'ApogeeHeals',env=env,check=True)
                    for spec in ('combat_event_burst_spec.lua', 'threat_discovery_access_spec.lua', 'party_threat_spec.lua', 'party_threat_burst_spec.lua'):
                        if (children/'ApogeeHeals/tests'/spec).is_file():
                            subprocess.run(['lua','tests/'+spec],cwd=children/'ApogeeHeals',env=env,check=True)
                    subprocess.run(['lua','tests/fixed_debuffs_spec.lua'],cwd=children/'ApogeeHeals',env=env,check=True)
                    subprocess.run(['lua','tests/binding_recovery_spec.lua'],cwd=children/'ApogeeHeals',env=env,check=True)
                    if (children/'ApogeeHeals/tests/penance_spec.lua').is_file():
                        subprocess.run(['lua','tests/penance_spec.lua'],cwd=children/'ApogeeHeals',env=env,check=True)
                if (children/'ApogeeHeals/tests/target_state_spec.lua').is_file():
                    subprocess.run(['lua','tests/target_state_spec.lua'],cwd=children/'ApogeeHeals',env=env,check=True)
                subprocess.run(['lua','tests/startup_failure_spec.lua'],cwd=children/'ApogeeHeals',env=env,check=True)
                if (children/'ApogeeGroupAlert/tests/minimum_level_spec.lua').is_file():
                    group='ApogeeGroupAlert'+('Dev' if family=='DEV' else '')
                    group_env=dict(env,APOGEE_GROUP_RUNTIME_ROOT=str(Path(folder)/group),APOGEE_GROUP_RUNTIME_NAME=group)
                    subprocess.run(['lua','tests/minimum_level_spec.lua'],cwd=children/'ApogeeGroupAlert',env=group_env,check=True)
                    if (children/'ApogeeGroupAlert/tests/class_settings_spec.lua').is_file():
                        subprocess.run(['lua','tests/class_settings_spec.lua'],cwd=children/'ApogeeGroupAlert',env=group_env,check=True)
                    if (children/'ApogeeGroupAlert/tests/playstyle_settings_spec.lua').is_file():
                        subprocess.run(['lua','tests/playstyle_settings_spec.lua'],cwd=children/'ApogeeGroupAlert',env=group_env,check=True)
                    if (children/'ApogeeGroupAlert/tests/whispers_spec.lua').is_file():
                        subprocess.run(['lua','tests/whispers_spec.lua'],cwd=children/'ApogeeGroupAlert',env=group_env,check=True)
                    if (children/'ApogeeGroupAlert/tests/whisper_sweep_spec.lua').is_file():
                        subprocess.run(['lua','tests/whisper_sweep_spec.lua'],cwd=children/'ApogeeGroupAlert',env=group_env,check=True)
                    if (children/'ApogeeGroupAlert/tests/whisper_classes_spec.lua').is_file():
                        subprocess.run(['lua','tests/whisper_classes_spec.lua'],cwd=children/'ApogeeGroupAlert',env=group_env,check=True)
                    if (children/'ApogeeGroupAlert/tests/whisper_who_spec.lua').is_file():
                        subprocess.run(['lua','tests/whisper_who_spec.lua'],cwd=children/'ApogeeGroupAlert',env=group_env,check=True)
                    if (children/'ApogeeGroupAlert/tests/whisper_autohide_spec.lua').is_file():
                        subprocess.run(['lua','tests/whisper_autohide_spec.lua'],cwd=children/'ApogeeGroupAlert',env=group_env,check=True)
                    if (children/'ApogeeGroupAlert/tests/whisper_groups_spec.lua').is_file():
                        subprocess.run(['lua','tests/whisper_groups_spec.lua'],cwd=children/'ApogeeGroupAlert',env=group_env,check=True)
                    if (children/'ApogeeGroupAlert/tests/whisper_who_chat_spec.lua').is_file():
                        subprocess.run(['lua','tests/whisper_who_chat_spec.lua'],cwd=children/'ApogeeGroupAlert',env=group_env,check=True)
                    for spec in ('whisper_compact_spec.lua', 'whisper_level_spec.lua'):
                        if (children/'ApogeeGroupAlert/tests'/spec).is_file():
                            subprocess.run(['lua', 'tests/'+spec], cwd=children/'ApogeeGroupAlert', env=group_env, check=True)
                keybinds='ApogeeKeybinds'+('Dev' if family=='DEV' else '')
                subprocess.run(['lua',str(ROOT/'tests/distribution/strafe_coexistence.lua'),str(Path(folder)/keybinds),keybinds],
                               cwd=children/'ApogeeEssentials',env=env,check=True)
                env.update(APOGEE_KEYBINDS_RUNTIME_ROOT=str(Path(folder)/keybinds),
                           APOGEE_KEYBINDS_RUNTIME_NAME=keybinds, APOGEE_KEYBINDS_TEST_SIMULATED='1',
                           APOGEE_KEYBINDS_TEST_ERA='1' if target=='era' else '0')
                if target != 'era':
                    subprocess.run(['lua','tests/dual_spec_spec.lua'],cwd=children/'ApogeeKeybinds',env=env,check=True)
                if target != 'era' and (children/'ApogeeKeybinds/tests/world_lifecycle_spec.lua').is_file():
                    subprocess.run(['lua','tests/world_lifecycle_spec.lua'],cwd=children/'ApogeeKeybinds',env=env,check=True)
                subprocess.run(['lua','tests/startup_failure_spec.lua'],cwd=children/'ApogeeKeybinds',env=env,check=True)
                subprocess.run(['lua','tests/aphb_distribution_spec.lua'],cwd=children/'ApogeeKeybinds',env=env,check=True)
                if (children/'ApogeeKeybinds/tests/focus_assist_spec.lua').is_file():
                    subprocess.run(['lua','tests/focus_assist_spec.lua'],cwd=children/'ApogeeKeybinds',env=env,check=True)
                if (children/'ApogeeKeybinds/tests/focus_follow_spec.lua').is_file():
                    subprocess.run(['lua','tests/focus_follow_spec.lua'],cwd=children/'ApogeeKeybinds',env=env,check=True)
                if (children/'ApogeeKeybinds/tests/focus_regressions_spec.lua').is_file():
                    subprocess.run(['lua','tests/focus_regressions_spec.lua'],cwd=children/'ApogeeKeybinds',env=env,check=True)
                if (children/'ApogeeKeybinds/tests/focus_layouts_spec.lua').is_file():
                    subprocess.run(['lua','tests/focus_layouts_spec.lua'],cwd=children/'ApogeeKeybinds',env=env,check=True)
                if target=='forever-offline':
                    keybinds='ApogeeKeybinds'+('Dev' if family=='DEV' else '')
                    env.update(APOGEE_KEYBINDS_RUNTIME_ROOT=str(Path(folder)/keybinds),
                               APOGEE_KEYBINDS_RUNTIME_NAME=keybinds, APOGEE_KEYBINDS_TEST_SIMULATED='1')
                    subprocess.run(['lua','tests/explosives_spec.lua'],cwd=children/'ApogeeKeybinds',env=env,check=True)
                    if (children/'ApogeeKeybinds/tests/marker_defaults_spec.lua').is_file():
                        subprocess.run(['lua','tests/marker_defaults_spec.lua'],cwd=children/'ApogeeKeybinds',env=env,check=True)
                    if (children/'ApogeeKeybinds/tests/vanguard_default_spec.lua').is_file():
                        subprocess.run(['lua','tests/vanguard_default_spec.lua'],cwd=children/'ApogeeKeybinds',env=env,check=True)
                    if (children/'ApogeeKeybinds/tests/intercept_default_spec.lua').is_file():
                        subprocess.run(['lua','tests/intercept_default_spec.lua'],cwd=children/'ApogeeKeybinds',env=env,check=True)
                    if (children/'ApogeeKeybinds/tests/thunder_clap_cleave_spec.lua').is_file():
                        subprocess.run(['lua','tests/thunder_clap_cleave_spec.lua'],cwd=children/'ApogeeKeybinds',env=env,check=True)
                    if (children/'ApogeeKeybinds/tests/shield_block_revenge_spec.lua').is_file():
                        subprocess.run(['lua','tests/shield_block_revenge_spec.lua'],cwd=children/'ApogeeKeybinds',env=env,check=True)
                    if (children/'ApogeeKeybinds/tests/warrior_defaults_spec.lua').is_file():
                        subprocess.run(['lua','tests/warrior_defaults_spec.lua'],cwd=children/'ApogeeKeybinds',env=env,check=True)
                    if (children/'ApogeeKeybinds/tests/shout_countdown_spec.lua').is_file():
                        subprocess.run(['lua','tests/shout_countdown_spec.lua'],cwd=children/'ApogeeKeybinds',env=env,check=True)
                    if (children/'ApogeeKeybinds/tests/shout_reminder_integration_spec.lua').is_file():
                        subprocess.run(['lua','tests/shout_reminder_integration_spec.lua'],cwd=children/'ApogeeKeybinds',env=env,check=True)
                    if (children/'ApogeeKeybinds/tests/self_buff_countdown_spec.lua').is_file():
                        subprocess.run(['lua','tests/self_buff_countdown_spec.lua'],cwd=children/'ApogeeKeybinds',env=env,check=True)
                    stats='ApogeeStats'+('Dev' if family=='DEV' else '')
                    subprocess.run(['lua','tests/test_tooltip.lua',str(Path(folder)/stats),stats],cwd=children/'ApogeeStats',check=True)
                    for spec in ('test_stat_policy.lua', 'test_auction.lua'):
                        subprocess.run(['lua','tests/'+spec,str(Path(folder)/stats),stats],cwd=children/'ApogeeStats',check=True)
                    if (children/'ApogeeStats/tests/test_loot.lua').is_file():
                        subprocess.run(['lua','tests/test_loot.lua',str(Path(folder)/stats),stats],cwd=children/'ApogeeStats',check=True)
                        self.assertEqual(d.toc_info(files[stats+'/'+stats+'.toc'])[0]['SavedVariablesPerCharacter'], stats+'LootDB')
                else:
                    stats='ApogeeStats'+('Dev' if family=='DEV' else '')
                    for spec in ('test_era.lua', 'test_era_ui.lua', 'test_era_startup.lua'):
                        subprocess.run(['lua','tests/'+spec,str(Path(folder)/stats),stats],cwd=children/'ApogeeStats',check=True)
                    subprocess.run(['lua','tests/test_era_ui.lua',str(Path(folder)/stats),stats,'preloaded'],cwd=children/'ApogeeStats',check=True)
                for child in self.era['children'] if target=='era' else self.future['children']:
                    n=child['name']+('Dev' if family=='DEV' else '')
                    meta,runtime=d.toc_info(files[n+'/'+n+'.toc'])
                    self.assertEqual(meta['Dependencies'],master)
                    self.assertEqual(meta['X-Apogee-UI-API'],'1')
                    for old in ('ApogeeHealsMinimapButton','ApogeeKeybindsMinimapButton'):
                        self.assertFalse(any(old.encode() in files[n+'/'+p] for p in runtime))
                meta,_=d.toc_info(files[master+'/'+master+'.toc'])
                self.assertEqual(meta['SavedVariablesPerCharacter'],name+'DB')

    def test_support_source_api_and_dependencies_fail_closed(self):
        for field,value in [('commit','0'*40),('sourceChild','ApogeeHeals'),('subdirectory','../outside'),('apiVersion',2),('placement','hidden')]:
            lock=copy.deepcopy(self.era); lock['supportModules'][0][field]=value
            with self.assertRaises(ValueError): era.family_files(lock,SOURCES)
        for mutate in ('missing','mixed','corrupt'):
            lock=copy.deepcopy(self.era)
            if mutate=='missing': lock.pop('supportModules')
            elif mutate=='mixed': lock['children'][0]['uiApi']=2
            else: lock['supportModules'][0]['files']['Client.lua']='0'*64
            with self.assertRaises(ValueError): era.family_files(lock,SOURCES)
        child=copy.deepcopy(self.future['children'][0]); tree=d.source_tree(SOURCES/child['name'],child['commit'])
        files={p:tree[p] for p in child['files']}
        files[child['toc']]=files[child['toc']].replace(b'Dependencies: ApogeeUI',b'Dependencies: ApogeeUIDev')
        with self.assertRaises(ValueError): d.child_contract(child,files)

    def test_runtime_policy_is_explicit_and_validated(self):
        for source, reader in ((self.era, era.read_lock), (self.future, d.read_lock)):
            self.assertEqual(source['runtimePolicy'], 'capabilities-v1')
            unknown=copy.deepcopy(source); unknown['runtimePolicy']='unknown'
            with tempfile.TemporaryDirectory() as folder:
                path=Path(folder)/'lock.json'; path.write_bytes(d.canonical(unknown))
                with self.assertRaisesRegex(ValueError, 'Unknown runtime policy'): reader(path)
            standalone=copy.deepcopy(source); standalone['supportModules'][0].pop('placement')
            with self.assertRaisesRegex(ValueError, 'embedded master'): support.gate_bytes(standalone,b'')

    def test_generated_settings_with_real_shared_owner(self):
        for target in ('era','forever-offline'):
            selected = os.environ.get('APOGEE_TEST_TARGET')
            if selected and selected != ('classic-era' if target == 'era' else 'forever'): continue
            with self.subTest(target=target),tempfile.TemporaryDirectory() as folder:
                for family in ('PROD','DEV'):
                    payload = (era.family_files(self.era,SOURCES,family) if target=='era'
                               else dual.family_files(self.future,SOURCES,family))[0]
                    m.put(Path(folder)/family,payload)
                command=['lua',str(ROOT/'tests/distribution/shared_settings.lua'),folder,'launcher']
                if target != 'era':
                    command.extend(['--dual-spec', '--official-only'])
                subprocess.run(command,check=True)
                subprocess.run(['lua',str(ROOT/'tests/distribution/master_selection.lua'),folder,target],check=True)

    def test_upgrade_from_era7_receipt_requires_closed_install(self):
        with tempfile.TemporaryDirectory() as folder:
            client=Path(folder)/'_classic_era_'; client.mkdir()
            # Model the exact legacy root/TOC shape with receipt-verified bytes.
            # Historical frozen packages are tested independently below.
            previous_files={p:body for p,body in self.payload.items() if not p.startswith('ApogeeUIDev/')}
            for path,body in list(previous_files.items()):
                if path.endswith('.toc'):
                    previous_files[path]=b'\n'.join(line for line in body.split(b'\n')
                        if not line.startswith((b'## Dependencies:',b'## X-Apogee-UI-API:')))
            m.put(client/'Interface/AddOns',previous_files)
            receipt={'schema':1,'status':'installed','target':'classic-era','family':'DEV','client':str(client),
                     'names':era.LEGACY_NAMES,'after':m.hashes(previous_files)}
            desired,known,preview,docs=era.prepare(client,self.payload,receipt)
            self.assertTrue(any(p.endswith('.toc') for p in preview['writes']))
            with self.assertRaises(ValueError): era.verify_live_update(self.payload,preview,receipt)
            # No live writes occurred in preflight, and rollback remains available.
            self.assertEqual(m.hashes(m.managed(client/'Interface/AddOns',era.LEGACY_NAMES)),receipt['after'])

    def test_future_installer_and_publisher_support_inventory(self):
        # Filesystem and acceptance fixtures only: never touches a live installation.
        payload=dual.family_files(self.future,SOURCES,'DEV')[0]
        with tempfile.TemporaryDirectory() as folder:
            root=Path(folder); client=root/'client'; (client/'Interface/AddOns').mkdir(parents=True)
            known={'schema':1,'files':{},'legacyTocHashes':[]}
            result=installer.install(client,payload,known,root/'backup')
            self.assertEqual(result['status'],'installed')
            self.assertTrue(result['activation']['restartRequired'])
            self.assertEqual(m.rollback(root/'backup')['status'],'rolled-back')
            version='1.14.99'
            accepted={'accepted':True,'runtimeFiles':{}}
            for family in ('PROD','DEV'):
                lock=copy.deepcopy(self.future); lock['version']=version
                files=dual.family_files(lock,SOURCES,family)[0]
                accepted['runtimeFiles'][family]={p:d.sha(b) for p,b in files.items() if p.endswith('.lua')}
            acceptance=root/'acceptance.json'; acceptance.write_text(json.dumps(accepted))
            selected=root/'selected.lock.json'; selected.write_bytes(d.canonical(lock))
            with patch.object(dual,'LOCK',selected),patch.object(publisher,'ACCEPTANCE',acceptance):
                archive=publisher.payload(SOURCES,version)
                self.assertTrue(archive)

    def test_standalone_upgrade_and_rollback_both_targets(self):
        for target, lock in [('era',self.era), ('forever',self.future)]:
            old=copy.deepcopy(lock); old['supportModules'][0].pop('placement')
            old.pop('runtimePolicy', None) # Model the archived standalone policy explicitly.
            old.pop('devDiagnosticsSha256', None) # No embedded DEV launcher in that package.
            build=lambda selected: era.family_files(selected,SOURCES)[0] if target=='era' else dual.family_files(selected,SOURCES,'DEV')[0]
            payload, prior=build(lock),build(old)
            self.assertIn('ApogeeUIDev/ApogeeUIDev.toc',prior)
            self.assertFalse(any(p.startswith('ApogeeUIDev/') for p in payload))
            with self.subTest(target=target), tempfile.TemporaryDirectory() as folder:
                root=Path(folder); client=root/('_classic_era_' if target=='era' else 'client')
                m.put(client/'Interface/AddOns',prior)
                # Harmless unrecognized files must survive migration and rollback.
                note='ApogeeUIDev/my-notes.txt'
                m.put(client/'Interface/AddOns',{note:b'owner note'})
                receipt={'schema':1,'status':'installed','target':'classic-era','family':'DEV',
                         'client':str(client),'names':list({p.split('/')[0] for p in prior}), 'after':m.hashes(prior)}
                if target=='era':
                    desired,known,preview,_=era.prepare(client,payload,receipt)
                    names=era.NAMES
                    with self.assertRaises(ValueError): era.verify_live_update(payload,preview,receipt)
                else:
                    desired,known,names,preview,_=installer.prepare(client,payload,{'schema':1,'files':{},'legacyTocHashes':[]},previous=receipt)
                    self.assertTrue(installer.activation(preview)['restartRequired'])
                retired=preview['retired']
                self.assertEqual(set(retired),{p for p in prior if p.startswith('ApogeeUIDev/') and p.endswith(('.lua','.toc'))})
                result=m.apply(client,desired,known,root/'backup',preview,names,atomic_files=True,retired=retired)
                self.assertEqual(result['status'],'installed')
                self.assertTrue(all(not (client/'Interface/AddOns'/p).exists() for p in retired))
                self.assertEqual(m.tree(root/'backup/retired-files'),{p:prior[p] for p in retired})
                self.assertEqual((client/'Interface/AddOns'/note).read_bytes(),b'owner note')
                # Subsequent updates no longer see a stale runtime or addon entry.
                result.update(target='classic-era',family='DEV')
                if target=='era':
                    _,_,next_preview,_=era.prepare(client,payload,result)
                    era.verify_live_update(payload,next_preview,result)
                    self.assertFalse(next_preview['retired'])
                self.assertEqual(m.rollback(root/'backup')['status'],'rolled-back')
                self.assertEqual(m.managed(client/'Interface/AddOns',names),dict(prior,**{note:b'owner note'}))
                # Modified or unreceipted runtime cannot be retired.
                p='ApogeeUIDev/Client.lua'; (client/'Interface/AddOns'/p).write_bytes(b'owner edit')
                with self.assertRaises(ValueError):
                    support.retire_support(payload,m.managed(client/'Interface/AddOns',names),receipt)

    def test_frozen_forever_archives_byte_identical(self):
        # Pin the historical fixture: the selected release may advance independently.
        lock=json.loads(subprocess.check_output(['git','show',
            'e59948198d2b768f5bd00e9e1ca7f3f05365731a:distribution/candidate.lock.json'],cwd=ROOT))
        expected={'PROD':'34a6f788db78068effa231576bd03eb674daaf2db9d486fdce6502b72b7f8a2c',
                  'DEV':'1d78e89a95d563fc2d41e7394745fff3b4333a3dbf5caa0644096f048a243234'}
        for family,digest in expected.items():
            files,_=dual.family_files(lock,SOURCES,family)
            self.assertEqual(d.sha(d.zip_bytes(files)),digest)

    def test_released_1149_archives_byte_identical(self):
        # Hashes independently rebuilt with unmodified v1.14.9 main tooling.
        lock=json.loads(subprocess.check_output(['git','show',
            '5073f5f757b75304c43708bab76fceb3649de13b:distribution/candidate.lock.json'],cwd=ROOT))
        expected={'PROD':'c6c1f94108715e5074be3e3abba691de225eaee30cb7baf7e1ae18623509ebb7',
                  'DEV':'ffb07560d6668b83da73a11f7fd97c1f87af73a8faa92426eb20d62421137565'}
        for family,digest in expected.items():
            files,_=dual.family_files(lock,SOURCES,family)
            self.assertEqual(d.sha(d.zip_bytes(files)),digest)

    def test_historical_era10_archive_byte_identical(self):
        lock=json.loads(subprocess.check_output(['git','show',
            'e62a0d785a8d9a1150923a80116a9586557ce916:distribution/era/candidate.lock.json'],cwd=ROOT))
        files,_=era.family_files(lock,SOURCES)
        self.assertEqual(d.sha(d.zip_bytes(files)),
            '2eec2a6b43fdd774020ea16e32e8eccb4c6e070722b975919453720bf9b858dc')

if __name__=='__main__': unittest.main()
