/**
 * Youth Skill Development and Internship Finder - Client-Side Script
 * Enhanced SaaS Interactive Engine
 */

document.addEventListener('DOMContentLoaded', function () {
    // -----------------------------------------------------------------
    // 1. RECOMMENDATIONS PHASE FILTERING (Module 1)
    // -----------------------------------------------------------------
    const phaseFilterButtons = document.querySelectorAll('.phase-filter-btn');
    const recCards = document.querySelectorAll('.rec-card');

    if (phaseFilterButtons.length > 0) {
        phaseFilterButtons.forEach(btn => {
            btn.addEventListener('click', function () {
                // Update active state
                phaseFilterButtons.forEach(b => {
                    b.classList.remove('active', 'btn-navy-primary');
                    b.classList.add('btn-outline-secondary');
                });
                this.classList.remove('btn-outline-secondary');
                this.classList.add('active', 'btn-navy-primary');

                const targetPhase = this.getAttribute('data-phase');

                recCards.forEach(card => {
                    if (targetPhase === 'all' || card.getAttribute('data-phase') === targetPhase) {
                        card.style.display = 'block';
                    } else {
                        card.style.display = 'none';
                    }
                });
            });
        });
    }

    // -----------------------------------------------------------------
    // 2. TOPIC COMPLETION CHECKLIST & PROGRESS TRACKING (Module 1 UX)
    // -----------------------------------------------------------------
    const topicCheckboxes = document.querySelectorAll('.topic-complete-checkbox');
    const progressFill = document.getElementById('learningProgressFill');
    const progressText = document.getElementById('learningProgressText');

    function updateTopicProgress() {
        if (!topicCheckboxes.length) return;

        let completedCount = 0;
        topicCheckboxes.forEach(cb => {
            const key = cb.getAttribute('data-key');
            if (cb.checked) {
                completedCount++;
                const card = cb.closest('.rec-card');
                if (card) card.classList.add('is-completed');
                if (key) localStorage.setItem('rec_complete_' + key, 'true');
            } else {
                const card = cb.closest('.rec-card');
                if (card) card.classList.remove('is-completed');
                if (key) localStorage.removeItem('rec_complete_' + key);
            }
        });

        const percent = Math.round((completedCount / topicCheckboxes.length) * 100);
        if (progressFill) {
            progressFill.style.width = percent + '%';
            progressFill.setAttribute('aria-valuenow', percent);
        }
        if (progressText) {
            progressText.innerText = `${completedCount} of ${topicCheckboxes.length} Topics Completed (${percent}%)`;
        }
    }

    if (topicCheckboxes.length > 0) {
        // Restore completed state from localStorage
        topicCheckboxes.forEach(cb => {
            const key = cb.getAttribute('data-key');
            if (key && localStorage.getItem('rec_complete_' + key) === 'true') {
                cb.checked = true;
            }
            cb.addEventListener('change', updateTopicProgress);
        });
        updateTopicProgress();
    }

    // -----------------------------------------------------------------
    // 3. PRINT / SAVE LEARNING PLAN (Module 1)
    // -----------------------------------------------------------------
    const printBtn = document.getElementById('printPathBtn');
    if (printBtn) {
        printBtn.addEventListener('click', function () {
            window.print();
        });
    }

    // -----------------------------------------------------------------
    // 4. INTERNSHIPS SEARCH & CATEGORY FILTER TABS (Module 2)
    // -----------------------------------------------------------------
    const internshipSearchInput = document.getElementById('internshipSearchInput');
    const orgTypeFilterSelect = document.getElementById('orgTypeFilter');
    const domainFilterSelect = document.getElementById('domainFilter');
    const locationFilterSelect = document.getElementById('locationFilter');
    const workModeFilterSelect = document.getElementById('workModeFilter');
    const verifiedFilterSelect = document.getElementById('verifiedFilter');
    const resetFiltersBtn = document.getElementById('resetFiltersBtn');
    const internshipCards = document.querySelectorAll('.internship-col');
    const countDisplay = document.getElementById('matchingCountDisplay');

    // Keyboard shortcut: '/' focuses the search input
    document.addEventListener('keydown', function (e) {
        if (e.key === '/' && document.activeElement.tagName !== 'INPUT' && document.activeElement.tagName !== 'TEXTAREA') {
            if (internshipSearchInput) {
                e.preventDefault();
                internshipSearchInput.focus();
            }
        }
    });

    function filterInternshipCards() {
        if (!internshipCards.length) return;

        const searchTerm = internshipSearchInput ? internshipSearchInput.value.toLowerCase().trim() : '';
        const orgTypeVal = orgTypeFilterSelect ? orgTypeFilterSelect.value : 'all';
        const domainVal = domainFilterSelect ? domainFilterSelect.value : 'all';
        const locationVal = locationFilterSelect ? locationFilterSelect.value : 'all';
        const workModeVal = workModeFilterSelect ? workModeFilterSelect.value : 'all';
        const verifiedVal = verifiedFilterSelect ? verifiedFilterSelect.value : 'all';

        let visibleCount = 0;

        internshipCards.forEach(cardCol => {
            const card = cardCol.querySelector('.internship-card');
            if (!card) return;

            const title = (card.getAttribute('data-title') || '').toLowerCase();
            const org = (card.getAttribute('data-org') || '').toLowerCase();
            const domain = (card.getAttribute('data-domain') || '');
            const orgType = (card.getAttribute('data-org-type') || '');
            const location = (card.getAttribute('data-location') || '');
            const workMode = (card.getAttribute('data-work-mode') || '');
            const isVerified = (card.getAttribute('data-verified') || '');
            const desc = (card.getAttribute('data-desc') || '').toLowerCase();

            // Match Search
            let matchesSearch = true;
            if (searchTerm) {
                matchesSearch = title.includes(searchTerm) || 
                                org.includes(searchTerm) || 
                                domain.toLowerCase().includes(searchTerm) || 
                                desc.includes(searchTerm);
            }

            // Match Org Type
            let matchesOrgType = true;
            if (orgTypeVal !== 'all') {
                if (orgTypeVal === 'Government') {
                    matchesOrgType = orgType.includes('Government');
                } else if (orgTypeVal === 'Private') {
                    matchesOrgType = orgType.includes('Private') || orgType.includes('Startup');
                } else {
                    matchesOrgType = orgType === orgTypeVal;
                }
            }

            // Match Domain
            let matchesDomain = (domainVal === 'all' || domain.includes(domainVal));

            // Match Location
            let matchesLocation = (locationVal === 'all' || location.includes(locationVal));

            // Match Work Mode
            let matchesWorkMode = (workModeVal === 'all' || workMode === workModeVal);

            // Match Verified
            let matchesVerified = true;
            if (verifiedVal === '1') {
                matchesVerified = (isVerified === '1');
            } else if (verifiedVal === '0') {
                matchesVerified = (isVerified === '0');
            }

            if (matchesSearch && matchesOrgType && matchesDomain && matchesLocation && matchesWorkMode && matchesVerified) {
                cardCol.style.display = 'block';
                visibleCount++;
            } else {
                cardCol.style.display = 'none';
            }
        });

        if (countDisplay) {
            countDisplay.innerText = visibleCount;
        }

        const noResultsMsg = document.getElementById('noResultsMessage');
        if (noResultsMsg) {
            noResultsMsg.style.display = (visibleCount === 0) ? 'block' : 'none';
        }
    }

    if (internshipSearchInput) {
        internshipSearchInput.addEventListener('input', filterInternshipCards);
    }
    if (orgTypeFilterSelect) {
        orgTypeFilterSelect.addEventListener('change', filterInternshipCards);
    }
    if (domainFilterSelect) {
        domainFilterSelect.addEventListener('change', filterInternshipCards);
    }
    if (locationFilterSelect) {
        locationFilterSelect.addEventListener('change', filterInternshipCards);
    }
    if (workModeFilterSelect) {
        workModeFilterSelect.addEventListener('change', filterInternshipCards);
    }
    if (verifiedFilterSelect) {
        verifiedFilterSelect.addEventListener('change', filterInternshipCards);
    }

    if (resetFiltersBtn) {
        resetFiltersBtn.addEventListener('click', function () {
            if (internshipSearchInput) internshipSearchInput.value = '';
            if (orgTypeFilterSelect) orgTypeFilterSelect.value = 'all';
            if (domainFilterSelect) domainFilterSelect.value = 'all';
            if (locationFilterSelect) locationFilterSelect.value = 'all';
            if (workModeFilterSelect) workModeFilterSelect.value = 'all';
            if (verifiedFilterSelect) verifiedFilterSelect.value = 'all';

            // Also reset active tabs
            const categoryTabBtns = document.querySelectorAll('.category-tab-btn');
            categoryTabBtns.forEach(b => {
                b.classList.remove('active', 'btn-navy-primary');
                b.classList.add('btn-outline-secondary');
            });
            if (categoryTabBtns[0]) {
                categoryTabBtns[0].classList.remove('btn-outline-secondary');
                categoryTabBtns[0].classList.add('active', 'btn-navy-primary');
            }

            filterInternshipCards();
        });
    }

    // Category Tabs click handler
    const categoryTabBtns = document.querySelectorAll('.category-tab-btn');
    if (categoryTabBtns.length > 0) {
        categoryTabBtns.forEach(btn => {
            btn.addEventListener('click', function () {
                categoryTabBtns.forEach(b => {
                    b.classList.remove('active', 'btn-navy-primary');
                    b.classList.add('btn-outline-secondary');
                });
                this.classList.remove('btn-outline-secondary');
                this.classList.add('active', 'btn-navy-primary');

                const selectedCategory = this.getAttribute('data-category');
                if (orgTypeFilterSelect) {
                    orgTypeFilterSelect.value = selectedCategory;
                }
                filterInternshipCards();
            });
        });
    }

    // -----------------------------------------------------------------
    // 5. INTERNSHIP DETAILS MODAL POPULATION
    // -----------------------------------------------------------------
    const detailModal = document.getElementById('internshipDetailModal');
    if (detailModal) {
        detailModal.addEventListener('show.bs.modal', function (event) {
            const button = event.relatedTarget;
            if (!button) return;

            const title = button.getAttribute('data-bs-title');
            const org = button.getAttribute('data-bs-org');
            const orgType = button.getAttribute('data-bs-org-type');
            const domain = button.getAttribute('data-bs-domain');
            const location = button.getAttribute('data-bs-location');
            const workMode = button.getAttribute('data-bs-work-mode');
            const stipend = button.getAttribute('data-bs-stipend');
            const duration = button.getAttribute('data-bs-duration');
            const deadline = button.getAttribute('data-bs-deadline');
            const source = button.getAttribute('data-bs-source');
            const appUrl = button.getAttribute('data-bs-url');
            const desc = button.getAttribute('data-bs-desc');
            const verified = button.getAttribute('data-bs-verified');

            document.getElementById('modalTitle').textContent = title;
            document.getElementById('modalOrg').textContent = org;
            document.getElementById('modalDomain').textContent = domain;
            document.getElementById('modalLocation').textContent = `${location} (${workMode})`;
            document.getElementById('modalStipend').textContent = stipend;
            document.getElementById('modalDuration').textContent = duration;
            document.getElementById('modalDeadline').textContent = deadline;
            document.getElementById('modalSource').textContent = source;
            document.getElementById('modalDesc').textContent = desc;

            const modalApplyLink = document.getElementById('modalApplyLink');
            if (modalApplyLink) {
                modalApplyLink.href = appUrl;
            }

            const modalBadge = document.getElementById('modalVerifiedBadge');
            if (modalBadge) {
                if (verified === '1') {
                    modalBadge.className = 'badge bg-success-subtle text-success border border-success';
                    modalBadge.innerHTML = '<i class="bi bi-patch-check-fill me-1"></i> Official Verified Portal Opportunity';
                } else {
                    modalBadge.className = 'badge bg-warning-subtle text-warning-emphasis border border-warning';
                    modalBadge.innerHTML = '<i class="bi bi-info-circle me-1"></i> Sample Demonstration Record';
                }
            }
        });
    }

    // -----------------------------------------------------------------
    // 6. FORM SUBMISSION LOADING STATE
    // -----------------------------------------------------------------
    const profileForm = document.getElementById('academicProfileForm');
    const generateBtn = document.getElementById('generateBtn');
    if (profileForm && generateBtn) {
        profileForm.addEventListener('submit', function () {
            generateBtn.disabled = true;
            generateBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-2" role="status" aria-hidden="true"></span>Analyzing Profile & Building Learning Path...';
        });
    }

    // Initialize initial filter check
    if (internshipCards.length > 0) {
        filterInternshipCards();
    }
});
