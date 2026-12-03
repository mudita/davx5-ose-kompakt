# Keys kept by move_frontitude_files.py after a pull.
#
# The Frontitude "Settings" project covers every settings-related screen on
# Kompakt, so a pull brings in far more keys than this app uses. The move
# script drops every line that matches nothing here, exactly as the Settings
# app's own resources module does.
#
# Adding an RFrontitude.string.<key> reference means adding the key here too —
# otherwise the next pull removes the string and the build breaks.
#
# An entry matches anywhere in the line, so a key that is the prefix of another
# key drags that one in too. Such entries carry the closing quote to pin them to
# one key: 'common_label_sun' alone also keeps common_label_sunday.

filter_keys = [
    '<?xml version="1.0" encoding="utf-8"?>',
    '<resources',
    '</resources>',
    'calendar_accountsync_button_synchronizenow',
    'calendar_accountsync_dialog_body_nothingwillsynchronizewithyour',
    'calendar_accountsync_dialog_body_sharecalendarandeventsbetween',
    'calendar_accountsync_dialog_body_sharecontactsbetweenyourlinked',
    'calendar_accountsync_dialog_body_synchronizenowtoimportyourselected',
    'calendar_accountsync_dialog_body_youcannowimportselectedgoogle',
    'calendar_accountsync_dialog_body_youwontseedatafromyourgoogle',
    'calendar_accountsync_dialog_button_enablecalendarsync',
    'calendar_accountsync_dialog_button_enablecontactsync',
    'calendar_accountsync_dialog_button_enablesync"',
    'calendar_accountsync_dialog_button_importnow',
    'calendar_accountsync_dialog_button_linkaccount',
    'calendar_accountsync_dialog_h1_accountlinked',
    'calendar_accountsync_dialog_h1_disablecalendarsync',
    'calendar_accountsync_dialog_h1_disablecontactsync',
    'calendar_accountsync_dialog_h1_enablecalendarsync',
    'calendar_accountsync_dialog_h1_enablecontactsync',
    'calendar_accountsync_dialog_h1_linkagoogleaccount',
    'calendar_accountsync_dialog_h1_permissionchanged',
    'calendar_accountsync_dialog_h1_permissionsgranted',
    'calendar_accountsync_dialog_h1_removeaccount',
    'calendar_accountsync_error_dialog_body_disablingpermissionswillremove',
    'calendar_accountsync_error_dialog_body_enablecalendarandcontactsynchronization',
    'calendar_accountsync_error_dialog_body_linkyouraccountagain"',
    'calendar_accountsync_error_dialog_body_usetheleftsideswitchtoallowaccountlinking',
    'calendar_accountsync_error_dialog_body_usetheleftsideswitchtoallowaccountsyncronization',
    'calendar_accountsync_error_dialog_body_wecouldntsyncronizewithyyour',
    'calendar_accountsync_error_dialog_button_removeaccount',
    'calendar_accountsync_error_dialog_h1_accountlinkerror',
    'calendar_accountsync_error_dialog_h1_accountsyncfailed',
    'calendar_accountsync_error_dialog_h1_yoursyncisoff',
    'calendar_accountsync_error_h1_couldntconnecttogoogle',
    'calendar_accountsync_error_h1_couldntsetupyouraccount',
    'calendar_accountsync_status_connectingtogoogle',
    'calendar_accountsync_status_lastsync',
    'calendar_accountsync_status_notsyncedyet',
    'calendar_accountsync_status_settingupyouraccount',
    'calendar_accountsync_status_syncisoff',
    'common_all_error_h1_youreusingoffline',
    'common_button_disable',
    'common_button_ok',
    'common_button_skip',
    'common_button_synchronize',
    'common_dialog_button_cancel',
    'common_dialog_button_enable',
    'common_dialog_button_later',
    'common_dialog_button_tryagain',
    'common_error_body_opensettingstocheck',
    'common_error_dialog_body_freesomespaceinyourphone',
    'common_error_dialog_h1_storageisfull',
    'common_label_calendar',
    'common_label_contacts',
    'common_label_fri"',
    'common_label_linkedaccount',
    'common_label_mon"',
    'common_label_nointernetconnection',
    'common_label_sat"',
    'common_label_sun"',
    'common_label_thu"',
    'common_label_today"',
    'common_label_tue"',
    'common_label_wed"',
    'common_label_yesterday"',
    'common_status_synchronizing',
    'settings_twowaygoogle_body_synchronizeyourcalendarandcontacts',
]
