# uncompyle6 version 3.9.3
# Python bytecode version base 3.7.0 (3394)
# Decompiled from: Python 3.7.9 (tags/v3.7.9:13c94747c7, Aug 17 2020, 18:58:18) [MSC v.1900 64 bit (AMD64)]
# Embedded file name: T:\InGame\Gameplay\Scripts\Server\account_rewards\account_reward_globals.py
# Compiled at: 2025-06-06 01:13:17
# Size of source mod 2**32: 776 bytes
_account_reward_cache_version = 0

def get_account_reward_cache_version():
    global _account_reward_cache_version
    return _account_reward_cache_version


def increment_account_reward_cache_version():
    global _account_reward_cache_version
    _account_reward_cache_version += 1
