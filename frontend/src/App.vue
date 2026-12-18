<template>
  <div>
    <div class="flex h-screen w-screen" id="page">
      <div class="h-full border-r bg-gray-50" id="side-content">
        <Sidebar />
      </div>
      <div class="flex-1 flex flex-col h-full overflow-auto" id="main-content">
        <router-view v-if="studentStore.currentStudentInfo" class="flex-1 overflow-auto" />
        <MissingData
          v-else
          message="No pupils or applications are linked to this account. Please contact the school if you expected to see one."
        />
      </div>
    </div>
  </div>
  <Toasts />
</template>

<script setup>
import Sidebar from '@/components/Sidebar.vue'
import MissingData from '@/components/MissingData.vue'
import { RouterView } from 'vue-router'
import { Toasts } from 'frappe-ui'
import { createResource } from 'frappe-ui'
import { useExternalScriptApi } from '@/stores/external_script_api'
import { useStudentStore } from '@/stores/student'

const studentStore = useStudentStore()

const stylingResource = createResource({
  url: 'onehash_education.onehash_education.doctype.education_settings.education_settings.get_portal_css',
  auto: true,
  onSuccess: (css) => {
    const existing = document.getElementById('external-css-style')
    if (existing) {
      existing.remove()
    }

    const style = document.createElement('style')
    style.id = 'external-css-style'
    style.innerHTML = css
    document.head.appendChild(style)
  },
  onError: (err) => {
    console.error('Failed to fetch portal CSS:', err)
  },
})

const scriptResource = createResource({
  url: 'onehash_education.onehash_education.doctype.education_settings.education_settings.get_portal_js',
  auto: true,
  onSuccess: (jsCode) => {
    const externalScriptStore = useExternalScriptApi()

    const ctx = externalScriptStore

    try {
      const fn = new Function('ctx', jsCode)

      fn(ctx)
    } catch (err) {
      console.error('Failed to execute external JS:', err)
    }
  },
  onError: (err) => {
    console.error('Failed to fetch portal JS:', err)
  },
})
</script>
